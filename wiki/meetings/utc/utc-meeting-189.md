---
type: Meeting
title: "UTC Meeting #189"
description: "2026-10-26〜28のUTC #189。公開議事録草案に基づきUnicode 19.0の工程・文字、仕様、CJKの決定を辿る。"
slug: utc-meeting-189
body: UTC
bodies: [UTC]
meeting: 189
date: 2026-10-26/28
location: Nancy, France / online
documents: [utc-l2-26-231, utc-l2-26-232, utc-l2-26-233, utc-l2-26-234, utc-l2-26-235, utc-l2-26-236, utc-l2-26-237, utc-l2-26-238, utc-l2-26-239, utc-l2-26-240, utc-l2-26-241, utc-l2-26-260, utc-l2-26-261, utc-l2-26-262, utc-l2-26-263, utc-l2-26-237r, utc-l2-26-241r, utc-l2-26-242, utc-l2-26-226, pri-523, pri-555, pri-556, pri-561, pri-562, pri-563]
topics: [unicode-release-coordination-and-publication, script-encoding-pipeline, unicode-properties-and-algorithms, unihan-database-maintenance, emoji-repertoire-proposals, irg-working-process-and-liaison, cjk-horizontal-extensions, unicode-set-notation]
events: [sew-189-script-provisional-assignment-recommendations, esr-189-four-characters-directional-zwj-recommendations, utc-189-pri-523-555-556-review-closures, utc-189-unicode-19-plan-and-repertoire, utc-189-script-provisional-assignments, utc-189-emoji-19-repertoire, utc-189-cjk-horizontal-extensions, utc-189-finite-automata-approval, utc-189-uts61-publication-approval]
status: completed
tags: [meeting, utc, unicode-19]
timestamp: "2026-11-26T00:00:00+09:00"
---

# UTC Meeting \#189

## 概要

UTC \#189は2026-10-26〜28、Atelier national de recherche typographique の協力で Nancy, France と online で開催された。[議事録草案 L2/26-232](../../documents/utc-l2-26-232.md) は2026-11-12改訂、2026-11-23登録。会合の numbered decisions と action items を記録する。[Agenda L2/26-231](../../documents/utc-l2-26-231.md) と各 Working Group report は審議の入口となる。

## 主要議題

- [Script Encoding Pipeline](../../topics/script-encoding-pipeline.md): [SEW report](../../documents/utc-l2-26-239.md)、[新script の勧告 event](../../events/sew-189-script-provisional-assignment-recommendations.md)、[community 支援案](../../documents/utc-l2-26-219.md)。
- [Unihan](../../topics/unihan-database-maintenance.md): [CJK & Unihan 勧告](../../documents/utc-l2-26-238.md) が IRG \#67 の勧告と PRI feedback を Unicode 19.0 の変更案へ接続する。
- [Properties and Algorithms](../../topics/unicode-properties-and-algorithms.md): [PAG 勧告](../../documents/utc-l2-26-235.md)、finite automata、UTS \#61、UTR \#25、segmentation / security。
- [Emoji](../../topics/emoji-repertoire-proposals.md): [改訂ESR勧告 event](../../events/esr-189-four-characters-directional-zwj-recommendations.md) と20.0の受付予定。
- [Release coordination](../../topics/unicode-release-coordination-and-publication.md): [RMG report](../../documents/utc-l2-26-241.md)、[Editorial](../../documents/utc-l2-26-236.md)、[Charts](../../documents/utc-l2-26-240.md) の19.0計画。
- [ISO/IEC 10646](../../topics/iso-10646-edition-and-code-charts.md): [CDAM 1](../../documents/utc-l2-26-262.md) と [MA ToR consultation 結果](../../documents/utc-l2-26-263.md)。
- [SEQ report](../../documents/utc-l2-26-260.md): orthographic sequence の validation と normalization の設計。
- [SEI liaison report](../../documents/utc-l2-26-242.md): proposal支援・research・font・community活動。

## 決定事項

- [Unicode 19.0 の工程・repertoire 承認](../../events/utc-189-unicode-19-plan-and-repertoire.md)（189-C52〜C55）。
- [4 script の暫定割当](../../events/utc-189-script-provisional-assignments.md)（189-C35〜C37、C51）。既存 block への暫定追加、Leibniz の15記号、Indic properties は [議事録要約](../../documents/utc-l2-26-232.md) へ。
- [Unicode 19.0 の絵文字4文字と方向付き ZWJ sequence](../../events/utc-189-emoji-19-repertoire.md)（189-C33〜C34）。
- [CJK horizontal extensions 4件](../../events/utc-189-cjk-horizontal-extensions.md)（189-C8〜C11）。G-source UNC と source・glyph の更新は [議事録要約](../../documents/utc-l2-26-232.md) へ。
- [Finite automata の仕様・データ追加](../../events/utc-189-finite-automata-approval.md)（189-C24）、UTR \#25 Revision 17 の公開承認（189-C31）、[UTS \#61 の公開承認](../../events/utc-189-uts61-publication-approval.md)（189-C32）。

## 後続確認

- UTC \#190 に向けて、189-A96 / A132の MeitY への照会と、189-A129の既存 Maya numerals の property 再検討を追う。
- 2026-12-30締切の受付は [PRI \#561](../../documents/pri-561.md) の一般 feedback、[PRI \#562](../../documents/pri-562.md) の UAX \#15、[PRI \#563](../../documents/pri-563.md) の UAX \#41 から確認する。次の締切日は議事録で2027-03-23と記録されている。
- [Recently Closed Action Items](../../documents/utc-l2-26-233.md) と [PRI review終了](../../events/utc-189-pri-523-555-556-review-closures.md) に、前回からの作業完了とレビュー受付終了の記録をまとめる。

## 出典

- `utc-l2-26-231` - <https://www.unicode.org/L2/L2026/26231.htm>（registry date: 2026-10-23）
- `utc-l2-26-235` - <https://www.unicode.org/L2/L2026/26235-utc189-properties-recs.pdf>（registry date: 2026-10-20）
- `utc-l2-26-237r` - <https://www.unicode.org/L2/L2026/26237r-esr-report-utc-189.pdf>（registry date: 2026-10-27）
- `utc-l2-26-238` - <https://www.unicode.org/L2/L2026/26238-cjk-unihan-wg-utc189.pdf>（registry date: 2026-10-19）
- `utc-l2-26-239` - <https://www.unicode.org/L2/L2026/26239-sew-report-utc189.pdf>（registry date: 2026-10-24）
- `utc-l2-26-241r` - <https://www.unicode.org/L2/L2026/26241r-rmg-report-utc189.pdf>（registry date: 2026-10-27）
- `utc-l2-26-263` - <https://www.unicode.org/L2/L2026/26263-isoiec-jtc1-sc2-n5073-summary-consultation.zip>（registry date: 2026-10-16）
- `utc-l2-26-242` - <https://www.unicode.org/L2/L2026/26242-sei-report-october2026.pdf>（registry date: 2026-10-26）
- `pri-523` - <https://www.unicode.org/review/pri523/>
- `pri-555` - <https://www.unicode.org/review/pri555/>
- `pri-556` - <https://www.unicode.org/review/pri556/>
- `pri-561` - <https://www.unicode.org/review/pri561/>
- `utc-l2-26-232` - <https://www.unicode.org/L2/L2026/26232.htm>（registry date: 2026-11-23、Revision date: 2026-11-12）
