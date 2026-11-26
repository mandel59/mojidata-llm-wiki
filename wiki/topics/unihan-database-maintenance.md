---
type: Topic
title: Unihan Database Maintenance
description: Unihan database、関連 k* properties、release updates の保守論点。data format / syntax は専用 topic に分割する。
slug: unihan-database-maintenance
bodies: [UTC, IRG, WG2]
documents: [utc-l2-19-281, utc-l2-19-282, utc-l2-19-328, utc-l2-22-133, utc-l2-22-181, utc-l2-24-012, utc-l2-24-067, utc-l2-24-165, utc-l2-25-213, utc-l2-26-068, utc-l2-26-074, utc-l2-26-084, utc-l2-26-099, utc-l2-26-102, utc-l2-26-105, utc-l2-26-151, utc-l2-26-157, utc-l2-26-215, utc-l2-26-216, pri-534, pri-546, pri-558, utc-l2-26-112, utc-l2-26-134, utc-l2-26-148, wg2-n5354, irg-n2826, utc-l2-26-238, utc-l2-26-266, utc-l2-26-232]
topics: [unihan-data-format-and-property-syntax, ucv-nucv-lists, v-source-representative-glyph-issues, cjk-hybrid-characters, cjk-multi-syllabic-and-abbreviation-characters, ideographic-variation-database, kzvariant]
status: active
tags: [unihan, uax38, uts37, cjk, properties]
events: [ivd-2026-08-03-moji-joho-registration, unicode-13-kzvariant-data-overhaul, utc-189-cjk-horizontal-extensions]
timestamp: "2026-10-13T00:00:00+09:00"
meetings: [utc-meeting-189]
---

# Unihan Database Maintenance

## 概要

Unihan Database Maintenance は、CJK Unified Ideographs に付与される `k*` properties、Unihan database の release updates、個別 property value の追加・変更・削除を追う umbrella topic である。代表字形や source reference の変更は、最終的に `kRSUnicode`、`kTotalStrokes`、`kIRG_*Source`、`kMandarin`、variant properties などの Unihan property 更新として反映される。

Data file の field structure、property syntax、IVD file format、`RSIndex.txt` separator、`kTotalStrokes` と IRG review data の接続は [Unihan Data Format and Property Syntax](unihan-data-format-and-property-syntax.md) に分割する。このページでは、property / release maintenance の入口と、関連文書の全体像を保つ。

UTC \#188 は `kIRG_SGSource`、CJKV Components source prefixes、Unicode 18.0 の Unihan corrections を進め、[PRI \#558](../documents/pri-558.md) が Unicode 19.0 向け UAX \#38 draft を review している。[L2/26-216](../documents/utc-l2-26-216.md) の `kTabooVariant` は別の未採択 proposal である。

## 経緯

| 日付 | Body | 文書 | できごと |
| --- | --- | --- | --- |
| 2019-07-18 | UTC | [L2/19-281](../documents/utc-l2-19-281.md) | John H. Jenkins が `kZVariant` field の 93-pair data set を提案し、既存 field content の置き換えを求めた。 |
| 2019-07-18 | UTC | [L2/19-282](../documents/utc-l2-19-282.md) | John H. Jenkins が `kSpoofingVariant` field の 48-pair initial data set を提案した。 |
| 2019-10-03 | UTC | [L2/19-328](../documents/utc-l2-19-328.md) | William T. Nelson が `kSpoofingVariant` data の review discipline と text data availability を問題にし、note で `kZVariant` data にも同じ issue があると述べた。 |
| 2022-08-23 | UTC | [L2/22-181](../documents/utc-l2-22-181.md) | Ken Lunde が provisional Unihan property `kJapanese` を提案。Moji Jōhō Kiban に基づき、Japanese readings を hiragana / katakana で記録する。 |
| 2024-01-11 | UTC | [L2/24-012](../documents/utc-l2-24-012.md) | CJK & Unihan Group が UTC \#178 向けに UAX \#38 / Unihan database updates、UAX \#45 updates、`kMandarin` review results を勧告した。 |
| 2024-04-19 | UTC | [L2/24-067](../documents/utc-l2-24-067.md) | CJK & Unihan Working Group が UTC \#179 向けに `kMandarin` review requests、`kDefinition` syntax revert、UAX \#45 FutureWS additions を勧告した。 |
| 2024-07-11 | UTC | [L2/24-165](../documents/utc-l2-24-165.md) | CJK & Unihan Working Group が UTC \#180 向けに追加の `kMandarin` review、Extension J / U+5CC0 follow-up、UAX \#45 additions を勧告した。 |
| 2025-08-19 | UTC | [L2/25-213](../documents/utc-l2-25-213.md) | HarJIT が `kJapanese` に含まれる Katakana 表記の kun'yomi を調査し、definition と values の修正を提案。 |
| 2026-02-10 | UTC | [L2/26-068](../documents/utc-l2-26-068.md) | Vietnam が U+2B8A0 の V-source representative glyph と `kRSUnicode` / `kTotalStrokes` の変更を提案した。 |
| 2026-03-05 | UTC | [L2/26-074](../documents/utc-l2-26-074.md) | Ken Lunde が Japanese new / old variants 用 provisional Unihan properties `kJapaneseNewVariant` と `kJapaneseOldVariant` を提案した。 |
| 2026-03-26 | UTC | [L2/26-084](../documents/utc-l2-26-084.md) | CLDR TC と Apple Localization and Release Engineering が、169 characters の `kMandarin` additions / changes へ feedback した。 |
| 2026-04-03 | UTC | [L2/26-105](../documents/utc-l2-26-105.md) | Proposed Update UAX \#38 Revision 40。Unicode 18.0.0 向けに Unihan database の説明、property、history を更新する。 |
| 2026-04-03 | UTC | [L2/26-112](../documents/utc-l2-26-112.md) | Proposed Update UTS \#37 Revision 15。Ideographic Variation Database と IVS 登録手順を更新する。 |
| 2026-04-11 | UTC | [L2/26-099](../documents/utc-l2-26-099.md) | CJK & Unihan Working Group が UTC \#187 向けに Unihan database additions / changes / removals、UAX \#38、UTS \#37 関連 action items をまとめた。 |
| 2026-05-21 | UTC | [L2/26-134](../documents/utc-l2-26-134.md) | `RSIndex.txt` syntax enhancement。simplified radical の区切りを `|` / `||` / `|||` で表す案。 |
| 2026-07-05 | UTC | [L2/26-148](../documents/utc-l2-26-148.md) | 458 ideographs の `kTotalStrokes` values を IRG N2951 FS & SC conventions と ORT metadata checking に合わせて変更する proposal。 |
| 2026-07-07 | PRI | [PRI \#534](../documents/pri-534.md) | UAX \#38 Revision 40 と Unihan data corrections の public review が close。feedback の一部は UTC \#186 / \#187 で review 済みで、後続分は UTC \#188 / final data で追う。 |
| 2026-07-31 closing | PRI | [PRI \#546](../documents/pri-546.md) | IVD Registrar が、Moji_Joho collection に 8 IVS を追加し、9 既登録 sequences を deprecated とする review を開いた。 |
| 2026-08-03 | IVD Registrar | [IVD 2026-08-03](../events/ivd-2026-08-03-moji-joho-registration.md) | PRI \#546 review 後の登録完了。正式データと使用非推奨の扱いは event を参照。 |

## 主な論点

`kZVariant` の定義・Unicode 13.0 向け全面見直しは [専用 topic](kzvariant.md)、正式データの変更は [release event](../events/unicode-13-kzvariant-data-overhaul.md) から読む。

### UAX \#38 と実データ更新

[L2/26-105](../documents/utc-l2-26-105.md) は UAX \#38 の proposed update であり、`L2/26-099` は [PRI \#534](../documents/pri-534.md) feedback と個別文書を UTC action item に変換する。`L2/26-099` では、`kIICore` syntax、`kOtherNumeric` description、`kSpoofingVariant`、`kIRG_GSource`、`kRSUnicode`、`kTotalStrokes` などが対象になった。Format / syntax の詳細は [Unihan Data Format and Property Syntax](unihan-data-format-and-property-syntax.md) に寄せる。

### 新しい provisional properties

[L2/26-074](../documents/utc-l2-26-074.md) と `L2/26-099` Section 21 は、`kJapaneseNewVariant` と `kJapaneseOldVariant` を provisional Unihan database properties として追加する流れを示す。初期 data は 400 ideographs 以上を対象とし、将来の追加には慎重な vetting が必要とされた。

### variant property data と review discipline

[L2/19-281](../documents/utc-l2-19-281.md) と [L2/19-282](../documents/utc-l2-19-282.md) は、それぞれ `kZVariant` と `kSpoofingVariant` の data set を Unihan database に入れる提案である。[L2/19-328](../documents/utc-l2-19-328.md) は、CJK variant / security-related data では author 以外の expert review、public review の時間、text-based data availability が必要だと指摘した。

[CJK Security Confusables](cjk-security-confusables.md) では、この variant property maintenance が UTS \#39 `confusables.txt` の候補生成とどう接続するかを扱う。

### readings と radical / stroke data

[L2/24-012](../documents/utc-l2-24-012.md)、[L2/24-067](../documents/utc-l2-24-067.md)、[L2/24-165](../documents/utc-l2-24-165.md) は、2024 年の CJK & Unihan recommendations として、`kMandarin` additions / changes を CLDR-TC review に回す action items を積み上げた。[L2/26-084](../documents/utc-l2-26-084.md) は、その action chain から生じた 169 characters の `kMandarin` feedback を整理した。

[L2/26-068](../documents/utc-l2-26-068.md) は U+2B8A0 の V-source representative glyph change に合わせて `kRSUnicode` と `kTotalStrokes` を変更する proposal で、詳細は [V-source Representative Glyph Issues](v-source-representative-glyph-issues.md) に分ける。[L2/26-134](../documents/utc-l2-26-134.md) と [L2/26-148](../documents/utc-l2-26-148.md) は、radical / stroke count 系 data の機械可読性と IRG review data との整合を扱うため、詳細は [Unihan Data Format and Property Syntax](unihan-data-format-and-property-syntax.md) から読む。

[UCV and NUCV Lists](ucv-nucv-lists.md) は Unihan property そのものではないが、unification / disunification boundary の参照表として、representative glyph、source reference、radical / stroke data の判断に影響する。

### `kJapanese` と kana readings

[L2/22-181](../documents/utc-l2-22-181.md) は、Moji Jōhō Kiban 由来の Japanese readings を hiragana / katakana で記録する `kJapanese` property を提案した。[L2/25-213](../documents/utc-l2-25-213.md) は、Katakana 表記が常に on'yomi とは限らず、taxonomic terms や non-Sino-Japanese loanwords などで Katakana 表記の kun'yomi が現れることを指摘する。これは kana character encoding ではなく、Unihan property definition と value corrections の保守問題として扱う。

### Moji_Joho IVD collection

[PRI \#546](../documents/pri-546.md) は、Moji Jōhō Kiban database の code point 対応更新に伴い、Moji_Joho IVD collection の追加登録を review した PRI である。後続の[IVD 2026-08-03 登録完了](../events/ivd-2026-08-03-moji-joho-registration.md)を collection maintenance の節目として追う。背景には [WG2 N5221](../documents/wg2-n5221.md) の JMJ horizontal extension があり、source reference addition が IVD sequence registration と既登録 sequence deprecation にも波及することを示している。

### CJK Hybrid Characters の property 設計

`IRG N2826` M65.24 は、CJK Hybrid Characters に Unihan database properties を付与する場合、IRG review process で IRG source references、Kangxi radical、stroke count、readings などの規則を議論できると整理した。CJKUI と別 block に置く場合でも、CJK text で使われる文字として検索・分類 data をどう持つかは [CJK Hybrid Characters](cjk-hybrid-characters.md) 側の未決点である。

## UTC \#189 に向けた CJK review

[L2/26-238](../documents/utc-l2-26-238.md) が IRG \#67 の UNC / source / glyph 勧告と PRI \#558 feedback をまとめる。kTabooVariant は mapping の方向・名称・対象選定の再検討を求め、provisional property の採択は勧告していない。Unicode 19.0 向けに承認された source / property / glyph 更新は [UTC \#189 議事録草案](../documents/utc-l2-26-232.md)、既存文字への参照追加は [horizontal extension の会合決定](../events/utc-189-cjk-horizontal-extensions.md) へ。

## 関連文書

- [L2/26-099](../documents/utc-l2-26-099.md)
- [L2/19-281](../documents/utc-l2-19-281.md) - `kZVariant` field data proposal。
- [L2/19-282](../documents/utc-l2-19-282.md) - `kSpoofingVariant` field data proposal。
- [L2/19-328](../documents/utc-l2-19-328.md) - `kSpoofingVariant` / `kZVariant` data review issue。
- [L2/22-133](../documents/utc-l2-22-133.md) - `kSpoofingVariant` / `kZVariant` の追加候補。
- [L2/22-181](../documents/utc-l2-22-181.md)
- [L2/24-012](../documents/utc-l2-24-012.md) - UTC \#178 CJK & Unihan recommendations。
- [L2/24-067](../documents/utc-l2-24-067.md) - UTC \#179 CJK & Unihan recommendations。
- [L2/24-165](../documents/utc-l2-24-165.md) - UTC \#180 CJK & Unihan recommendations。
- [L2/25-213](../documents/utc-l2-25-213.md)
- [L2/26-068](../documents/utc-l2-26-068.md) - U+2B8A0 の V-source representative glyph / property change。
- [L2/26-074](../documents/utc-l2-26-074.md) - `kJapaneseNewVariant` / `kJapaneseOldVariant` proposal。
- [L2/26-084](../documents/utc-l2-26-084.md) - 169 characters の `kMandarin` feedback。
- [L2/26-105](../documents/utc-l2-26-105.md) - Proposed Update UAX \#38。
- [PRI \#534](../documents/pri-534.md) - UAX \#38 Revision 40 と Unihan data corrections の public review record。
- [L2/26-112](../documents/utc-l2-26-112.md) - Proposed Update UTS \#37。
- [PRI \#546](../documents/pri-546.md) - Moji_Joho collection への IVS 追加登録の提案・review。登録完了は IVD 2026-08-03 event を参照。
- [L2/26-134](../documents/utc-l2-26-134.md) - RSIndex.txt syntax enhancement。
- [L2/26-148](../documents/utc-l2-26-148.md) - `kTotalStrokes` changes。

## 関連トピック

- [kZVariant](kzvariant.md)

- [Ideographic Variation Database](ideographic-variation-database.md)
- [Han Ideographic Scripts](../families/han-ideographic-scripts.md)
- [Unicode 18.0 Change Sources](unicode-18-change-sources.md)
- [Unihan Data Format and Property Syntax](unihan-data-format-and-property-syntax.md)
- [IRG Source Data and Representative Glyphs](irg-source-data-and-representative-glyphs.md)
- [V-source Representative Glyph Issues](v-source-representative-glyph-issues.md)
- [IRG Indexing Rules](irg-indexing-rules.md)
- [UCV and NUCV Lists](ucv-nucv-lists.md)
- [UAX \#45 / U-Source Ideographs](uax45-u-source-ideographs.md)
- [CJK Security Confusables](cjk-security-confusables.md)
- [CJK Hybrid Characters](cjk-hybrid-characters.md)
- [CJK Multi-Syllabic and Abbreviation Characters](cjk-multi-syllabic-and-abbreviation-characters.md)

## 出典

- `utc-l2-22-181` - <https://www.unicode.org/L2/L2022/22181-unihan-kjapanese.pdf>
- `utc-l2-19-281` - <https://www.unicode.org/L2/L2019/19281-prop-kzvariant.pdf>
- `utc-l2-19-282` - <https://www.unicode.org/L2/L2019/19282-prop-kspoofing-var.pdf>
- `utc-l2-19-328` - <https://www.unicode.org/L2/L2019/19328-nelson-spoofing.pdf>
- `utc-l2-22-133` - <https://www.unicode.org/L2/L2022/22133-kspoofing-kzvariant-cand.pdf>
- `utc-l2-25-213` - <https://www.unicode.org/L2/L2025/25213-katakana_kun-yomi.pdf>
- `utc-l2-24-012` - <https://www.unicode.org/L2/L2024/24012-cjk-unihan-group-utc178.pdf>
- `utc-l2-24-067` - <https://www.unicode.org/L2/L2024/24067-cjk-unihan-wg-utc179.pdf>
- `utc-l2-24-165` - <https://www.unicode.org/L2/L2024/24165-cjk-unihan-wg-utc180.pdf>
- `utc-l2-26-068` - <https://www.unicode.org/L2/L2026/26068-v-source-character-u2b8a0.pdf>
- `utc-l2-26-074` - <https://www.unicode.org/L2/L2026/26074-two-new-unihan-properties.pdf>
- `utc-l2-26-084` - <https://www.unicode.org/L2/L2026/26084-kMan-feedback.pdf>
- `utc-l2-26-099` - <https://www.unicode.org/L2/L2026/26099-cjk-unihan-wg-utc187.pdf>
- `utc-l2-26-105` - <https://www.unicode.org/L2/L2026/26105-uax38-40-update-pri534.pdf>
- `pri-534` - <https://www.unicode.org/review/pri534/>
- `utc-l2-26-112` - <https://www.unicode.org/L2/L2026/26112-uts37-15-update-pri541.pdf>
- `pri-546` - <https://www.unicode.org/ivd/pri/pri546/>
- `utc-l2-26-134` - <https://www.unicode.org/L2/L2026/26134-rsindex-syntax-change.pdf>
- `utc-l2-26-148` - <https://www.unicode.org/L2/L2026/26148-ktotalstrokes-changes.pdf>
- `utc-l2-26-238` - <https://www.unicode.org/L2/L2026/26238-cjk-unihan-wg-utc189.pdf>（registry date: 2026-10-19）
- `utc-l2-26-266` - <https://www.unicode.org/L2/L2026/26266-uax38-42-update-pri558.pdf>（registry date: 2026-10-16）
