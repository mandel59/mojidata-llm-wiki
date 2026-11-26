---
type: Topic
title: Maya Hieroglyph Encoding
description: Codical Maya と Classic Maya Hieroglyphs Extended-A の staged / unified encoding。
slug: maya-hieroglyph-encoding
bodies: [UTC, WG2]
documents: [utc-l2-26-145, utc-l2-26-145r, utc-l2-26-146, utc-l2-26-151, utc-l2-26-158, wg2-n5354, wg2-n5365, wg2-n5366, wg2-n5367, utc-l2-26-145r2, utc-l2-26-145r3, utc-l2-26-239, utc-l2-26-145r4, utc-l2-26-242, utc-l2-26-232]
meetings: [utc-meeting-188, wg2-meeting-73, utc-meeting-189]
status: provisional
tags: [script, maya, hieroglyphs, format-controls, extension]
timestamp: "2026-11-03T00:00:00+09:00"
events: [sew-189-script-provisional-assignment-recommendations, utc-189-script-provisional-assignments]
---

# Maya Hieroglyph Encoding

## 概要

Maya Hieroglyph Encoding は、Maya writing を Codical Maya base set と Classic Maya extensions に分けて、unified script として符号化する提案群を扱う topic である。[L2/26-145R4](../documents/utc-l2-26-145.md) Codical Maya Hieroglyphs と [L2/26-146](../documents/utc-l2-26-146.md) Maya Hieroglyphs Extended-A が提出されている。

旧版と Extended-A は in-progress draft / not for citation とされた。WG2 \#73 は `WG2 N5366` / `WG2 N5367` として同 proposals を受け取り、WG2 \#74 までの review を求めた。UTC \#188 minutes は採択 consensus を置いておらず、Codical proposal は会合後に Version 1.2、1.5、1.6を経て2026-10-27登録のVersion 1.81へ改訂された。

## 経緯

| 日付 | Body | 文書 | できごと |
| --- | --- | --- | --- |
| 2026-06-19 | WG2 | [WG2 N5366](../documents/utc-l2-26-145.md) | Postclassic codices を対象に Codical Maya Hieroglyphs Version 1.0 を base set として提出した。 |
| 2026-06-19 | WG2 | [WG2 N5367](../documents/utc-l2-26-146.md) | Classic Maya corpus の first extension tranche、Version 0.61 を提出した。 |
| 2026-06-22 | UTC | [L2/26-145](../documents/utc-l2-26-145.md) / [L2/26-146](../documents/utc-l2-26-146.md) | 同じ2提案を UTC Document Registry に登録した。 |
| 2026-06-26 | WG2 | [WG2 N5354](../documents/wg2-n5354.md) | WG2 \#73 M73.14 が [WG2 N5366](../documents/utc-l2-26-145.md) / [WG2 N5367](../documents/utc-l2-26-146.md) を WG2 \#74 までに review するよう National Bodies / liaison organizations に求めた。 |
| 2026-07-28/30 | UTC | [UTC Meeting \#188](../meetings/utc/utc-meeting-188.md) | [L2/26-158](../documents/utc-l2-26-158.md) の references には入ったが、minutes は Maya proposals の採択 consensus / action item を置かなかった。 |
| 2026-09-01 | UTC | [L2/26-145R](../documents/utc-l2-26-145.md) | Codical proposal Version 1.2 が property tables を含む改訂版として作成された。 |
| 2026-10-12 | UTC | [L2/26-145R2](../documents/utc-l2-26-145.md) | Version 1.5 を登録。property tables は481 signs と30 controls。 |
| 2026-10-19 | UTC | [L2/26-145R3](../documents/utc-l2-26-145.md) | Version 1.6、481文字と32 controls の2 block を提案。 |
| 2026-10-27 | UTC | [L2/26-145R4](../documents/utc-l2-26-145.md) | Version 1.81へ改訂。新規repertoireは引き続き481文字と32 controls。 |

## 主な論点

### Version 1.5 からの改訂

旧 Version 1.5 は481 signs と30 controls を列挙した。最新版の数・block / property ranges は [Version 1.81](../documents/utc-l2-26-145.md) に整理し、旧版の不一致を現在の提案の状態として持ち越さない。

### Codical Maya を base set にする

[L2/26-145](../documents/utc-l2-26-145.md) は Dresden、Madrid、Paris codices の standardized subset を first encoding target とする。Codical corpus は Classic Maya 全体より狭いが、surviving codices の sign repertoire と glyph-block structure を安定して比較できるとする。

### Classic Maya を extension として足す

[L2/26-146](../documents/utc-l2-26-146.md) は Codical set と unified encoding できない Classic Maya signs を Extended-A として追加する。差分を separate script ではなく font-level style / extension repertoire として扱う点が重要である。

### format controls と block composition

Maya hieroglyphic writing は glyph blocks と affixation を持つため、plain linear sequence だけでは表現できない。Codical proposal の format controls は Classic Maya proposal も依存するため、repertoire より先に text model / rendering model の妥当性を確認する必要がある。

Codical Version 1.81 は joiners、appearance modifiers、segment delimiters、compression controls、damage modifiers と proposed property values を示す。Extended-A draft はこの control set に依存する一方、`Properties` section が placeholder のままである。したがって両案は同時に review する必要があるが、仕様成熟度は同一ではない。

## UTC \#189の前後の改訂

最新版は [L2/26-145R4](../documents/utc-l2-26-145.md) Version 1.81。481文字と32 controls の2 block、計513文字を維持する。既存numeralsのScript値に関する本文とデータ案の不一致もdocument pageに記した。SEW review の節目は [canonical event](../events/sew-189-script-provisional-assignment-recommendations.md) へ。Extended-A は in process の別案として扱う。

189-C51 による暫定割当は [UTC の決定](../events/utc-189-script-provisional-assignments.md) を参照。

## 関連文書

- [L2/26-145](../documents/utc-l2-26-145.md) - Codical Maya Hieroglyphs。
- [L2/26-146](../documents/utc-l2-26-146.md) - Maya Hieroglyphs Extended-A。
- [WG2 N5354](../documents/wg2-n5354.md) - WG2 \#73 recommendations。
- [WG2 N5365](../documents/wg2-n5365.md) - SEI liaison contribution。

## 関連トピック

- [Script Encoding Pipeline](script-encoding-pipeline.md)

## 出典

- `utc-l2-26-145r` - <https://www.unicode.org/L2/L2026/26145r-codical-maya.pdf>
- `utc-l2-26-146` - <https://www.unicode.org/L2/L2026/26146-classic-maya.pdf>
- `wg2-n5366` - <https://www.unicode.org/wg2/docs/n5366-Codical_Maya_20260619.pdf>
- `wg2-n5367` - <https://www.unicode.org/wg2/docs/n5367-Classic_Maya_20260619.pdf>
- `wg2-n5354` - <https://www.unicode.org/wg2/docs/n5354-Mtg73-Paris-Recs-rev5.pdf>
- `utc-l2-26-145r2` - <https://www.unicode.org/L2/L2026/26145r2-codical-maya.pdf>
- `utc-l2-26-145r3` - <https://www.unicode.org/L2/L2026/26145r3-codical-maya.pdf>（registry date: 2026-10-19）
- `utc-l2-26-239` - <https://www.unicode.org/L2/L2026/26239-sew-report-utc189.pdf>（registry date: 2026-10-24）
- `utc-l2-26-145r4` - <https://www.unicode.org/L2/L2026/26145r4-codical-maya.pdf>（registry date: 2026-10-27）
