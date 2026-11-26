from __future__ import annotations

import hashlib
import html
import json
import re
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable
from urllib.parse import unquote, urljoin, urlparse, urlunparse


@dataclass(frozen=True)
class Link:
    text: str
    url: str


@dataclass(frozen=True)
class Cell:
    text: str
    links: tuple[Link, ...]


@dataclass(frozen=True)
class LinkSpan:
    text: str
    url: str
    start: int
    end: int


def clean_text(value: str) -> str:
    return " ".join(html.unescape(value).split())


class RegistryHTMLParser(HTMLParser):
    def __init__(self, base_url: str) -> None:
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.links: list[Link] = []
        self.rows: list[tuple[Cell, ...]] = []
        self.row_classes: list[tuple[str, ...]] = []
        self.pri_anchors: dict[str, str] = {}
        self._row_classes: tuple[str, ...] = ()

        self._row_cells: list[Cell] | None = None
        self._cell_text: list[str] | None = None
        self._cell_links: list[Link] | None = None

        self._anchor_href: str | None = None
        self._anchor_text: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_dict = dict(attrs)
        for attribute in ("id", "name"):
            anchor = attrs_dict.get(attribute) or ""
            if match := re.fullmatch(r"pri-?(\d+)", anchor, re.IGNORECASE):
                self.pri_anchors[str(int(match[1]))] = anchor
        if tag == "tr":
            self._row_cells = []
            self._row_classes = tuple((attrs_dict.get("class") or "").split())
        elif tag in {"td", "th"} and self._row_cells is not None:
            self._cell_text = []
            self._cell_links = []
        elif tag == "a":
            href = attrs_dict.get("href")
            if href:
                self._anchor_href = urljoin(self.base_url, href)
                self._anchor_text = []

    def handle_data(self, data: str) -> None:
        if self._cell_text is not None:
            self._cell_text.append(data)
        if self._anchor_text is not None:
            self._anchor_text.append(data)

    def _finish_anchor(self) -> None:
        if self._anchor_href is None or self._anchor_text is None:
            return
        link = Link(clean_text("".join(self._anchor_text)), self._anchor_href)
        self.links.append(link)
        if self._cell_links is not None:
            self._cell_links.append(link)
        self._anchor_href = None
        self._anchor_text = None

    def handle_endtag(self, tag: str) -> None:
        if tag == "a":
            self._finish_anchor()
        elif tag in {"td", "th"} and self._row_cells is not None and self._cell_text is not None:
            # Some IRG register rows omit the closing anchor tag before the cell ends.
            self._finish_anchor()
            self._row_cells.append(Cell(clean_text("".join(self._cell_text)), tuple(self._cell_links or [])))
            self._cell_text = None
            self._cell_links = None
        elif tag == "tr" and self._row_cells is not None:
            if self._row_cells:
                self.rows.append(tuple(self._row_cells))
                self.row_classes.append(self._row_classes)
            self._row_cells = None


class TextPositionHTMLParser(HTMLParser):
    BLOCK_TAGS = {
        "address",
        "blockquote",
        "br",
        "div",
        "dl",
        "dt",
        "dd",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "hr",
        "li",
        "ol",
        "p",
        "pre",
        "table",
        "tbody",
        "td",
        "tfoot",
        "th",
        "thead",
        "tr",
        "ul",
    }

    def __init__(self, base_url: str) -> None:
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.links: list[LinkSpan] = []
        self._parts: list[str] = []
        self._anchor_href: str | None = None
        self._anchor_text_start: int | None = None

    @property
    def text(self) -> str:
        return "".join(self._parts)

    @property
    def position(self) -> int:
        return sum(len(part) for part in self._parts)

    def append(self, value: str) -> None:
        if value:
            self._parts.append(value)

    def append_break(self) -> None:
        if not self._parts or self._parts[-1].endswith("\n"):
            return
        self._parts.append("\n")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in self.BLOCK_TAGS:
            self.append_break()
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self._anchor_href = urljoin(self.base_url, href)
                self._anchor_text_start = self.position

    def handle_data(self, data: str) -> None:
        self.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self._anchor_href and self._anchor_text_start is not None:
            end = self.position
            text = clean_text(self.text[self._anchor_text_start : end])
            self.links.append(LinkSpan(text, self._anchor_href, self._anchor_text_start, end))
            self._anchor_href = None
            self._anchor_text_start = None
        if tag in self.BLOCK_TAGS:
            self.append_break()


UTC_REVISION_SUFFIX_RE = r"R[0-9A-Z]*"
NUMBERED_REVISION_SUFFIX_RE = r"R\d*"
UTC_DOC_RE = re.compile(rf"^L2/(\d{{2}})-(\d{{3}})({UTC_REVISION_SUFFIX_RE})?$", re.IGNORECASE)
WG2_DOC_RE = re.compile(rf"^(?:WG2\s*)?N?(\d{{3,4}})({NUMBERED_REVISION_SUFFIX_RE})?$", re.IGNORECASE)
IRG_DOC_RE = re.compile(rf"^IRG\s+N(\d{{3,4}})({NUMBERED_REVISION_SUFFIX_RE})?(?:\s+\(unused\))?$", re.IGNORECASE)
PRI_DOC_RE = re.compile(r"^(?:PRI\s*)?#?\s*(\d{1,4})$", re.IGNORECASE)
UTC_URL_DOC_RE = re.compile(rf"(?<!\d)(\d{{2}})-?(\d{{3}})({UTC_REVISION_SUFFIX_RE})?(?=[._-]|$)", re.IGNORECASE)
WG2_URL_DOC_RE = re.compile(rf"(?:^|[/_-])n0*(\d{{3,4}})({NUMBERED_REVISION_SUFFIX_RE})?(?=[._-]|$)", re.IGNORECASE)
IRG_URL_DOC_RE = re.compile(rf"(?:^|[/_-])n0*(\d{{3,4}})({NUMBERED_REVISION_SUFFIX_RE})?(?=[._-]|$)", re.IGNORECASE)
PRI_URL_DOC_RE = re.compile(r"(?:^|[/_-])pri[-_]?0*(\d{1,4})(?=[._-]|$)", re.IGNORECASE)
DATE_RE = re.compile(r"\b(19|20)\d{2}-\d{2}-\d{2}\b")
PRI_DATE_RE = re.compile(r"\b((?:19|20)\d{2})[.-](\d{2})[.-](\d{2})\b")
PRI_LEGACY_HEADER_RE = re.compile(
    r"(?m)^\s*(\d{1,4})\s+(.+?)\s+((?:19|20)\d{2}[.-]\d{2}[.-]\d{2})\b"
)
VERSION_LINK_RE = re.compile(r"\b(original|previous|revision|revised|draft|proposed)\b", re.IGNORECASE)


def parse_html(html_text: str, base_url: str) -> RegistryHTMLParser:
    parser = RegistryHTMLParser(base_url)
    parser.feed(html_text)
    parser.close()
    return parser


def load_config(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def cache_path_for_url(cache_dir: Path, url: str, suffix: str = ".html") -> Path:
    parsed = urlparse(url)
    basename = Path(parsed.path).name or "index"
    digest = hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]
    safe_basename = re.sub(r"[^A-Za-z0-9._-]+", "_", basename)
    return cache_dir / f"{digest}-{safe_basename}{suffix if not safe_basename.endswith(suffix) else ''}"


def discover_register_urls(config: dict, root_html: str, latest_only: bool = False) -> list[str]:
    current_urls = list(
        dict.fromkeys(
            normalize_registry_url(url)
            for url in [config["latest_url"], *config.get("current_register_urls", [])]
        )
    )
    if latest_only:
        return current_urls

    if config.get("register_urls"):
        return sorted({normalize_registry_url(url) for url in config["register_urls"]} | set(current_urls))

    root_url = config["root_url"]
    parser = parse_html(root_html, root_url)
    patterns = [re.compile(pattern, re.IGNORECASE) for pattern in config.get("register_href_patterns", [])]
    urls: list[str] = []

    for link in parser.links:
        relative_part = link.url.removeprefix(root_url)
        if any(pattern.search(link.url) or pattern.search(relative_part) for pattern in patterns):
            urls.append(normalize_registry_url(link.url))

    urls.extend(current_urls)
    return sorted(set(urls))


def normalize_registry_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.netloc.lower() == "www.unicode.org" and parsed.scheme == "http":
        return urlunparse(parsed._replace(scheme="https"))
    return url


def parse_register_documents(
    registry: str, html_text: str, register_url: str, number_corrections: Iterable[dict] = ()
) -> list[dict]:
    if registry == "pri":
        return parse_pri_register_documents(html_text, register_url)

    parser = parse_html(html_text, register_url)
    entries: list[dict] = []
    number_corrections = tuple(number_corrections)

    duplicate_rows: list[dict] = []
    for row, classes in zip(parser.rows, parser.row_classes):
        row_entries = parse_row_entries(registry, row, register_url)
        for entry in row_entries:
            apply_number_correction(entry, number_corrections)
        entries.extend(row_entries)
        if registry == "irg" and "duplicate" in classes:
            duplicate_rows.extend(row_entries)

    urls_by_id: dict[str, set[str | None]] = {}
    for entry in entries:
        urls_by_id.setdefault(entry["entry_id"], set()).add(entry.get("document_url"))
    for entry in duplicate_rows:
        if len(urls_by_id[entry["entry_id"]]) <= 1:
            continue  # A distinct revision already has an unambiguous identity.
        original_id = entry["entry_id"]
        if not entry.get("document_url"):
            raise ValueError(f"cannot disambiguate duplicate registry document without URL: {original_id}")
        stem = Path(unquote(urlparse(entry["document_url"]).path)).stem
        suffix = re.sub(r"^n\d+r?\d*[-_]?", "", stem, flags=re.IGNORECASE)
        suffix = re.sub(r"[^a-z0-9]+", "-", suffix.lower()).strip("-")
        if not suffix:
            raise ValueError(f"cannot disambiguate duplicate registry document: {entry['document_url']}")
        entry["entry_id"] = f"{original_id}-{suffix}"
        entry["registry_duplicate_of"] = original_id

    return entries


def apply_number_correction(entry: dict, corrections: Iterable[dict]) -> None:
    """Apply only documented corrections to exact source URLs, retaining display text."""
    for correction in corrections:
        if entry.get("document_url") != correction["document_url"]:
            continue
        canonical = parse_doc_number(entry["registry"], correction["canonical_doc_number"])
        if canonical is None or not correction.get("reason") or not correction.get("evidence_url"):
            raise ValueError(f"invalid document number correction: {correction}")
        if entry["doc_number"] == canonical[1]:
            return  # The publisher has corrected the register itself.
        if entry["doc_number"] != correction["registry_doc_number"]:
            raise ValueError(f"source number changed for correction: {entry['document_url']}")
        entry["doc_number"], entry["entry_id"] = canonical[1:]
        entry["number_correction"] = {
            key: correction[key] for key in ("registry_doc_number", "reason", "evidence_url")
        }
        return


def parse_row(registry: str, row: tuple[Cell, ...], register_url: str) -> dict | None:
    entries = parse_row_entries(registry, row, register_url)
    return entries[0] if entries else None


def parse_row_entries(registry: str, row: tuple[Cell, ...], register_url: str) -> list[dict]:
    if not row:
        return []
    if registry == "pri":
        return parse_pri_row_entries(row, register_url)

    first = row[0].text
    full_row_text = clean_text(" ".join(cell.text for cell in row))
    parsed_number = parse_doc_number(registry, first)
    if parsed_number is None:
        return []

    all_links = [
        link for cell in row for link in cell.links
        if Path(urlparse(link.url).path).name.casefold() != "notposted"
    ]
    number_links = [link for link in row[0].links if link in all_links]
    document_url = number_links[0].url if number_links else None
    primary_number = choose_primary_doc_number(registry, parsed_number, document_url)

    entries = [
        make_catalog_entry(
            registry=registry,
            parsed_number=primary_number,
            row=row,
            register_url=register_url,
            full_row_text=full_row_text,
            all_links=all_links,
            document_url=document_url,
        )
    ]

    primary_base = doc_base_key(registry, primary_number[1])
    seen = {(entries[0]["entry_id"], entries[0].get("document_url"))}
    for link in all_links:
        if link.url == document_url:
            continue
        linked_number = parse_doc_number(registry, link.text) or parse_doc_number_from_url(registry, link.url)
        if linked_number is None:
            continue
        if doc_base_key(registry, linked_number[1]) != primary_base:
            continue
        if linked_number[2] == primary_number[2]:
            continue
        if not is_version_link(registry, link):
            continue

        entry = make_catalog_entry(
            registry=registry,
            parsed_number=linked_number,
            row=row,
            register_url=register_url,
            full_row_text=full_row_text,
            all_links=all_links,
            document_url=link.url,
        )
        key = (entry["entry_id"], entry.get("document_url"))
        if key not in seen:
            entries.append(entry)
            seen.add(key)

    return entries


def parse_pri_register_documents(html_text: str, register_url: str) -> list[dict]:
    if is_pri_legacy_register(register_url):
        return parse_pri_legacy_entries(html_text, register_url)

    table_entries: list[dict] = []
    parser = parse_html(html_text, register_url)
    for row in parser.rows:
        table_entries.extend(parse_pri_row_entries(row, register_url))
    if table_entries:
        return table_entries
    return parse_pri_legacy_entries(html_text, register_url)


def parse_pri_row_entries(row: tuple[Cell, ...], register_url: str) -> list[dict]:
    if len(row) < 3:
        return []
    parsed_number = parse_doc_number("pri", row[0].text)
    if parsed_number is None:
        return []

    date = normalize_pri_date(row[2].text)
    if not date:
        return []

    all_links = [link for cell in row for link in cell.links]
    title_links = list(row[1].links)
    document_url = title_links[0].url if title_links else pri_fragment_url(register_url, parsed_number[1])
    related_links = [
        {"text": link.text, "url": link.url}
        for link in all_links
        if link.url != document_url
    ]

    return [
        make_pri_catalog_entry(
            parsed_number=parsed_number,
            subject=row[1].text,
            source=row[3].text if len(row) > 3 else "",
            date=date,
            document_url=document_url,
            related_links=related_links,
            register_url=register_url,
            review_status=pri_review_status(register_url),
        )
    ]


def parse_pri_legacy_row_entries(
    row: tuple[Cell, ...], register_url: str, anchors: dict[str, str] | None = None
) -> list[dict]:
    if len(row) < 3:
        return []
    parsed_number = parse_doc_number("pri", row[0].text)
    if parsed_number is None:
        return []

    date = normalize_pri_date(row[2].text)
    if not date:
        return []

    all_links = [link for cell in row for link in cell.links]
    return [
        make_pri_catalog_entry(
            parsed_number=parsed_number,
            subject=row[1].text,
            source="",
            date=date,
            document_url=pri_fragment_url(register_url, parsed_number[1], anchors),
            related_links=[
                {"text": link.text, "url": link.url}
                for link in all_links
            ],
            register_url=register_url,
            review_status="resolved",
        )
    ]


def parse_pri_legacy_entries(html_text: str, register_url: str) -> list[dict]:
    table_entries: list[dict] = []
    table_parser = parse_html(html_text, register_url)
    for row in table_parser.rows:
        table_entries.extend(parse_pri_legacy_row_entries(row, register_url, table_parser.pri_anchors))
    if table_entries:
        return table_entries

    parser = TextPositionHTMLParser(register_url)
    parser.feed(html_text)
    parser.close()
    text = parser.text.replace("\xa0", " ")
    matches = list(PRI_LEGACY_HEADER_RE.finditer(text))
    entries: list[dict] = []

    for index, match in enumerate(matches):
        parsed_number = parse_doc_number("pri", match.group(1))
        if parsed_number is None:
            continue
        block_start = match.start()
        block_end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        links = [link for link in parser.links if block_start <= link.start < block_end]
        entries.append(
            make_pri_catalog_entry(
                parsed_number=parsed_number,
                subject=clean_text(match.group(2)),
                source="",
                date=normalize_pri_date(match.group(3)),
                document_url=pri_fragment_url(register_url, parsed_number[1], table_parser.pri_anchors),
                related_links=[
                    {"text": link.text, "url": link.url}
                    for link in links
                ],
                register_url=register_url,
                review_status="resolved",
            )
        )

    return entries


def make_pri_catalog_entry(
    *,
    parsed_number: tuple[str, str, str],
    subject: str,
    source: str,
    date: str,
    document_url: str,
    related_links: list[dict],
    register_url: str,
    review_status: str,
) -> dict:
    display_number, canonical_number, entry_id = parsed_number
    return {
        "entry_id": entry_id,
        "registry": "pri",
        "doc_number": canonical_number,
        "display_number": display_number,
        "subject": subject,
        "source": source,
        "date": date,
        "status": "available",
        "review_status": review_status,
        "document_url": document_url,
        "related_links": related_links,
        "register_url": register_url,
    }


def normalize_pri_date(value: str) -> str:
    match = PRI_DATE_RE.search(value)
    if not match:
        return clean_text(value)
    year, month, day = match.groups()
    return f"{year}-{month}-{day}"


def is_pri_legacy_register(register_url: str) -> bool:
    basename = Path(urlparse(register_url).path).name
    return basename in {"resolved-pri.html", "resolved-pri-100.html"}


def pri_fragment_url(register_url: str, doc_number: str, anchors: dict[str, str] | None = None) -> str:
    parsed = parse_doc_number("pri", doc_number)
    number = parsed[1].removeprefix("PRI #") if parsed else doc_number
    parsed_url = urlparse(register_url)
    fragment = (anchors or {}).get(number, f"pri-{number}")
    return urlunparse(parsed_url._replace(fragment=fragment))


def pri_review_status(register_url: str) -> str:
    parsed = urlparse(register_url)
    path = parsed.path.rstrip("/")
    if path.endswith("/review") or path.endswith("/review/index.html"):
        return "open"
    return "resolved"


def choose_primary_doc_number(
    registry: str,
    parsed_number: tuple[str, str, str],
    document_url: str | None,
) -> tuple[str, str, str]:
    if not document_url:
        return parsed_number

    url_number = parse_doc_number_from_url(registry, document_url)
    if url_number is None:
        return parsed_number
    if doc_base_key(registry, url_number[1]) != doc_base_key(registry, parsed_number[1]):
        return parsed_number
    if doc_revision(registry, url_number[1]) and not doc_revision(registry, parsed_number[1]):
        return url_number
    return parsed_number


def make_catalog_entry(
    *,
    registry: str,
    parsed_number: tuple[str, str, str],
    row: tuple[Cell, ...],
    register_url: str,
    full_row_text: str,
    all_links: list[Link],
    document_url: str | None,
) -> dict:
    display_number, canonical_number, entry_id = parsed_number
    subject = row[1].text if len(row) > 1 else ""
    source = row[2].text if len(row) > 2 else ""
    date = row[3].text if len(row) > 3 else ""
    if not DATE_RE.fullmatch(date):
        date_match = DATE_RE.search(full_row_text)
        date = date_match.group(0) if date_match else date

    status = "available" if document_url else "unposted"
    lowered = full_row_text.lower()
    if "unused" in lowered:
        status = "unused"
    elif "reserved" in lowered:
        status = "reserved"

    related_links = [
        {"text": link.text, "url": link.url}
        for link in all_links
        if link.url != document_url
    ]

    return {
        "entry_id": entry_id,
        "registry": registry,
        "doc_number": canonical_number,
        "display_number": display_number,
        "subject": subject,
        "source": source,
        "date": date,
        "status": status,
        "document_url": document_url,
        "related_links": related_links,
        "register_url": register_url,
    }


def parse_doc_number_from_url(registry: str, url: str) -> tuple[str, str, str] | None:
    basename = Path(urlparse(url).path).name

    if registry == "utc":
        match = UTC_URL_DOC_RE.search(basename)
        if not match:
            return None
        yy, number, revision = match.groups()
        return parse_doc_number("utc", f"L2/{yy}-{number}{revision or ''}")

    if registry == "wg2":
        match = WG2_URL_DOC_RE.search(basename)
        if not match:
            return None
        number, revision = match.groups()
        return parse_doc_number("wg2", f"WG2 N{int(number)}{revision or ''}")

    if registry == "irg":
        match = IRG_URL_DOC_RE.search(basename)
        if not match:
            return None
        number, revision = match.groups()
        return parse_doc_number("irg", f"IRG N{int(number)}{revision or ''}")

    if registry == "pri":
        match = PRI_URL_DOC_RE.search(basename)
        if not match:
            return None
        return parse_doc_number("pri", f"PRI #{int(match.group(1))}")

    raise ValueError(f"unknown registry: {registry}")


def doc_base_key(registry: str, doc_number: str) -> tuple[str, ...] | None:
    if registry == "utc":
        match = UTC_DOC_RE.search(doc_number)
        return match.group(1, 2) if match else None

    if registry == "wg2":
        match = WG2_DOC_RE.search(doc_number)
        return (str(int(match.group(1))),) if match else None

    if registry == "irg":
        match = IRG_DOC_RE.search(doc_number)
        return (str(int(match.group(1))),) if match else None

    if registry == "pri":
        match = PRI_DOC_RE.search(doc_number)
        return (str(int(match.group(1))),) if match else None

    raise ValueError(f"unknown registry: {registry}")


def doc_revision(registry: str, doc_number: str) -> str:
    if registry == "utc":
        match = UTC_DOC_RE.search(doc_number)
    elif registry == "wg2":
        match = WG2_DOC_RE.search(doc_number)
    elif registry == "irg":
        match = IRG_DOC_RE.search(doc_number)
    elif registry == "pri":
        match = PRI_DOC_RE.search(doc_number)
    else:
        raise ValueError(f"unknown registry: {registry}")
    if not match:
        return ""
    groups = match.groups()
    return ((groups[-1] if len(groups) > 1 else "") or "").upper()


def is_version_link(registry: str, link: Link) -> bool:
    if parse_doc_number(registry, link.text) is not None:
        return True
    return bool(VERSION_LINK_RE.search(link.text))


def parse_doc_number(registry: str, text: str) -> tuple[str, str, str] | None:
    if registry == "utc":
        match = UTC_DOC_RE.search(text)
        if not match:
            return None
        yy, number, revision = match.groups()
        revision = revision or ""
        display = f"L2/{yy}-{number}{revision.upper()}"
        canonical = display
        entry_id = f"utc-l2-{yy}-{number}{revision.lower()}"
        return display, canonical, entry_id

    if registry == "wg2":
        match = WG2_DOC_RE.search(text)
        if not match:
            return None
        number, revision = match.groups()
        revision = revision or ""
        display = f"WG2 N{number}{revision.upper()}"
        canonical = display
        entry_id = f"wg2-n{number}{revision.lower()}"
        return display, canonical, entry_id

    if registry == "irg":
        match = IRG_DOC_RE.search(text)
        if not match:
            return None
        number, revision = match.groups()
        revision = revision or ""
        display = f"IRG N{number}{revision.upper()}"
        canonical = display
        entry_id = f"irg-n{number}{revision.lower()}"
        return display, canonical, entry_id

    if registry == "pri":
        match = PRI_DOC_RE.search(text)
        if not match:
            return None
        number = str(int(match.group(1)))
        display = f"PRI #{number}"
        canonical = display
        entry_id = f"pri-{number}"
        return display, canonical, entry_id

    raise ValueError(f"unknown registry: {registry}")


def write_jsonl(path: Path, rows: Iterable[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True))
            fh.write("\n")


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows: list[dict] = []
    with path.open("r", encoding="utf-8") as fh:
        for line_number, line in enumerate(fh, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                rows.append(json.loads(stripped))
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {exc}") from exc
    return rows


def sort_key(entry: dict) -> tuple[str, int, str]:
    doc_number = entry.get("doc_number", "")
    number_match = re.search(r"(\d{2})-(\d{3})", doc_number)
    if number_match:
        return (entry.get("registry", ""), int(number_match.group(1)) * 1000 + int(number_match.group(2)), doc_number)
    number_match = re.search(r"N(\d{3,4})", doc_number, re.IGNORECASE)
    if number_match:
        return (entry.get("registry", ""), int(number_match.group(1)), doc_number)
    number_match = re.search(r"PRI\s*#(\d{1,4})", doc_number, re.IGNORECASE)
    if number_match:
        return (entry.get("registry", ""), int(number_match.group(1)), doc_number)
    return (entry.get("registry", ""), 0, doc_number)


def dedupe_entries(entries: Iterable[dict]) -> list[dict]:
    deduped: dict[tuple[str, str, str | None], dict] = {}
    for entry in entries:
        key = (entry["registry"], entry["entry_id"], entry.get("document_url"))
        previous = deduped.get(key)
        if previous is not None and entry["registry"] == "pri":
            # Retain the direct archive's metadata for a PRI linked by an index.
            preferred = entry
            if is_pri_legacy_register(previous.get("register_url") or "") and not is_pri_legacy_register(entry.get("register_url") or ""):
                preferred = previous
            merged = dict(preferred)
            register_urls = sorted({
                url for item in (previous, entry)
                for url in [item.get("register_url"), *item.get("register_urls", [])] if url
            })
            if len(register_urls) > 1:
                merged["register_urls"] = register_urls
            links: list[dict] = []
            for item in (previous, entry):
                for link in item.get("related_links", []):
                    if link.get("url") != merged.get("document_url") and link not in links:
                        links.append(link)
            if "related_links" in preferred:
                merged["related_links"] = links
            entry = merged
        deduped[key] = entry
    return sorted(deduped.values(), key=sort_key)


def index_catalog_entries(entries: Iterable[dict]) -> dict[str, dict]:
    """Build a lookup only from unique identities; never silently overwrite a document."""
    indexed: dict[str, dict] = {}
    for entry in entries:
        entry_id = entry.get("entry_id")
        if not isinstance(entry_id, str) or not entry_id:
            continue
        if entry_id in indexed:
            raise ValueError(f"ambiguous catalog entry_id {entry_id}: {indexed[entry_id].get('document_url')} / {entry.get('document_url')}")
        indexed[entry_id] = entry
    return indexed
