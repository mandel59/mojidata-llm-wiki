---
type: Topic
title: IRG Source Data and Representative Glyphs
description: IRG source references、representative glyphs、Unihan properties の修正論点。
slug: irg-source-data-and-representative-glyphs
bodies: [IRG, UTC, WG2]
documents: [irg-n743, irg-n891, irg-n1519, irg-n1528, irg-n1532r, irg-n2837, irg-n2860, irg-n2861, irg-n2864r, irg-n2868, irg-n2889r2, irg-n2909, irg-n2911, irg-n2916, irg-n2918, irg-n2919r, irg-n2923r, irg-n2927r, irg-n2928, irg-n2929r, irg-n2930, irg-n2935, irg-n2953, irg-n2954, irg-n2955, irg-n2956, irg-n2957, irg-n2958, irg-n2959, irg-n2962, irg-n2962r2, irg-n2963r3, irg-n2968, irg-n2970, irg-n2972, irg-n2974, irg-n2975, utc-l2-26-099, wg2-n5353, wg2-n5354, irg-n2939r, irg-n2976, irg-n2977, irg-n2984, irg-n2985, irg-n2986, irg-n2987, irg-n2983, irg-n2929r2, irg-n2988, irg-n2989, irg-n013, irg-n2946, irg-n360, utc-l2-26-238, irg-n3007, irg-n3008, irg-n3009, utc-l2-26-274, irg-n2982, irg-n3009r, utc-l2-26-232]
topics: [g-source-glyph-and-reference-issues, t-source-representative-glyph-issues, v-source-representative-glyph-issues, irg-disunified-ideographs, early-irg-history]
status: active
tags: [irg, unihan, source-data, representative-glyphs]
timestamp: "2026-11-03T00:00:00+09:00"
events: [irg-67-horizontal-extension-dispositions, irg-7-s-column-merge-into-g, utc-189-cjk-horizontal-extensions]
meetings: [utc-meeting-189, irg-meeting-68]
---

# IRG Source Data and Representative Glyphs

## 概要

IRG source data は、CJK Unified Ideographs の code chart、Unihan properties、member body source references を結びつける基盤である。representative glyph の修正、source reference の変更、`kIRG_*Source` property の追加・移動は、既に encoded された文字の identity、検索、chart rendering に影響する。

IRG Meeting \#67 agenda では、IRG \#66 の action items として持ち越された source reference / representative glyph 修正に加え、[IRG N2928](../documents/irg-n2928.md) / [IRG N2953](../documents/irg-n2953.md) 以降の個別 issue documents が Section 9.1 "Representative Glyph & Source Reference Issues" として束ねられている。

G-source に集中する `IRG N2954` から `IRG N2962` までの proposal / feedback chain は、[G-source Glyph and Source Reference Issues](g-source-glyph-and-reference-issues.md) に分割して追う。T-source の `IRG N2860` / `IRG N2861` / `IRG N2927R` chain と U+3097C の [IRG N2974](../documents/irg-n2974.md) は [T-source Representative Glyph Issues](t-source-representative-glyph-issues.md) に分ける。V-source / Nom evidence に基づく U+268A1 / U+268A2 と U+2B8A0 の論点は [V-source Representative Glyph Issues](v-source-representative-glyph-issues.md) に分割して追う。

## 経緯

| 年月 | Body | 文書 | できごと |
| --- | --- | --- | --- |
| 2002-04 | IRG | [IRG N891](../documents/irg-n891.md) | China が Extension C1 candidate list を提出し、後続の G-source evidence history の参照点になった。 |
| 2008-11 | IRG | [IRG N1519](../documents/irg-n1519.md) | China が CJK_D candidates の source evidence package を提出した。 |
| 2025-08 | IRG | [IRG N2860](../documents/irg-n2860.md) | Ma Shijie が 25 T-source glyphs の revision request を提出した。 |
| 2025-10 | IRG | [IRG N2861](../documents/irg-n2861.md) | TCA が [IRG N2860](../documents/irg-n2860.md) に response し、no change / mapping change / modification / pending に分類した。 |
| 2025-12 | IRG | [IRG N2918](../documents/irg-n2918.md) | Huáng Jùnliàng が U+3062B / U+30C68 の UK-source glyph を archival evidence に基づいて更新する提案を出した。 |
| 2026-02 | IRG | [IRG N2916](../documents/irg-n2916.md) | K-source KC-05216 / U+2DB7C について、glyph を三つの 兔 を含む形に直し、`kRSUnicode` を 77.24 へ変更する proposal が出た。 |
| 2026-03 | IRG | [IRG N2919R](../documents/irg-n2919r.md), [IRG N2923R](../documents/irg-n2923r.md) | G-source glyph / reference changes と horizontal extension candidates の大規模 proposal が出たが、Meeting \#66 では further discussion / China response 待ちになった。 |
| 2026-03 | IRG | [IRG N2927R](../documents/irg-n2927r.md) | TCA が U+2976E は glyph を 已 から 巳 に戻し、U+20885 は current glyph を維持すると整理した。 |
| 2026-03 | IRG | [IRG N2930](../documents/irg-n2930.md) | U+236AC、U+24A1E、U+24E82 の `GU` source references を `GHC` source references へ変更する提案が出た。 |
| 2026-03 | IRG | [IRG N2928](../documents/irg-n2928.md) | U+268A1 / U+268A2 の V-source glyph について、現行 component が意図されたものか、U+810A 脊 に戻すべきかが照会された。 |
| 2026-03 | IRG | [IRG N2911](../documents/irg-n2911.md), [IRG N2909](../documents/irg-n2909.md) | Meeting \#66 editorial report と recommendations が G / T / K / UK / V source の reference と representative glyph 修正を扱った。 |
| 2026-03 | IRG | [IRG N2953](../documents/irg-n2953.md) | [IRG N2928](../documents/irg-n2928.md) の follow-up として、U+268A1 / U+268A2 の V-source glyph 変更を検討する追加 evidence が提示された。 |
| 2026-04 | UTC | [L2/26-099](../documents/utc-l2-26-099.md) | CJK & Unihan Working Group が IRG \#66 recommendations と PRI feedback を UTC \#187 向け data / chart updates に変換した。 |
| 2026-04 | IRG / WG2 | [WG2 N5353](../documents/wg2-n5353.md) | Meetings \#65 / \#66 の glyph / source / `kRSUnicode` changes を集約し、M65 の対象件数 omission を訂正した。 |
| 2026-04 | IRG | [IRG N2954](../documents/irg-n2954.md), [IRG N2955](../documents/irg-n2955.md) | U+2CCA3 の G-source representative glyph が original evidence と合わない問題について、修正提案と feedback が出た。 |
| 2026-05 | IRG | [IRG N2956](../documents/irg-n2956.md), [IRG N2957](../documents/irg-n2957.md) | Extension C の GBK-source 5 characters について、glyph / source reference 修正案と feedback が出た。 |
| 2026-06 | IRG | [IRG N2958](../documents/irg-n2958.md), [IRG N2959](../documents/irg-n2959.md) | G-source glyph revision と SAT-source glyph issue が提出された。 |
| 2026-06 | WG2 | [WG2 N5354](../documents/wg2-n5354.md) | Recommendation M73.02 が [L2/26-099](../documents/utc-l2-26-099.md) の selected sections を CJK additions and changes として ISO/IEC 10646 CD に取り込むよう勧告した。 |
| 2026-07 | IRG | [IRG N2962](../documents/irg-n2962.md) | 9 G-source glyphs の revision request が提出された。 |
| 2026-08/09 | IRG | [IRG N2962R2](../documents/irg-n2962r2.md), [IRG N2963R3](../documents/irg-n2963r3.md), [IRG N2970](../documents/irg-n2970.md) | G-source 修正案への feedback と V-source horizontal extension の候補が加わった。 |
| 2026-09-24 | IRG | [IRG N2974](../documents/irg-n2974.md) | U+3097C の T-source glyph を ⿱敉目 に変更する提案が加わった。 |
| 2026-09-29 | IRG | [IRG N2975](../documents/irg-n2975.md) | TCA が U+3097C glyph change に同意し、更新 font を IRG と WG2 に提出した。 |
| 2026-09-30 | IRG | [IRG N2929R](../documents/irg-n2929r.md) | China の GCW-Source horizontal extension が9,178文字へ改訂された。 |
| 2026-10-08 | IRG | [IRG N2935](../documents/irg-n2935.md) | Meeting \#67 agenda Section 9.1 に representative glyph / source reference issues がまとまった。 |
| 2026-10-14 | IRG | [IRG N2989](../documents/irg-n2989.md) | UK が2 glyph changes に whole-character unifiability を条件として回答。 |

## 主な論点

### source reference を変えるか、representative glyph を変えるか

`IRG N2954` は、U+2CCA3 の current glyph が `Hanyu Fangyan Dacidian` の original evidence と一致しないとして、glyph normalization か `GU` source reference への変更を選択肢にした。`IRG N2955` は、original evidence に合わせて glyph を変更し、source reference は維持する方向を支持している。

`IRG N2956` は Extension C の GBK-source 5 characters について、glyph 更新と source reference 更新を混在させた提案である。`IRG N2957` は、それぞれの文字について、glyph を変えるべきもの、reference を変えるだけでよいものを分けて feedback している。

これらの G-source specific issue は [G-source Glyph and Source Reference Issues](g-source-glyph-and-reference-issues.md) に詳細を集約する。

T-source では、[IRG N2860](../documents/irg-n2860.md) が 25 T-source glyphs の revision request を出し、[IRG N2861](../documents/irg-n2861.md) が no change / mapping change / modification / pending に分けて response した。pending だった 2 characters は [IRG N2927R](../documents/irg-n2927r.md) で解消され、IRG Meeting \#66 と UTC / WG2 の Unicode 18.0 pipeline へ進んだ。詳細は [T-source Representative Glyph Issues](t-source-representative-glyph-issues.md) に集約する。

### evidence の強さ

[IRG N2928](../documents/irg-n2928.md) は、U+268A1 / U+268A2 の現行 V-source glyph component が意図されたものか、U+810A 脊 に戻すべきかを Vietnam NB と IRG に照会した。[IRG N2953](../documents/irg-n2953.md) は、従来 glyph を支持する evidence がある一方で、別資料に normalized form が見つかったことを示し、Vietnam NB が glyph 変更を再検討する根拠としている。`IRG N2909` の M66.15 は、Vietnam の確認では current representative glyph が意図通りであるものの、additional supporting evidence があれば将来変更提案があり得る、と整理している。

V-source 固有の evidence handling と UTC data update への接続は [V-source Representative Glyph Issues](v-source-representative-glyph-issues.md) に集約する。

### chart glyph convention と source convention

`IRG N2958` と `IRG N2962` は、original evidence、normal form、taboo form、G-source glyph convention、GB/T 11460-2025 などを根拠に G-source glyph 修正を求める。これは「source evidence に忠実な glyph」と「member body chart convention に合わせた glyph」の間で判断が必要になる領域である。

### Unicode / ISO progression との接続

`IRG N2935` は、G-source reference の一部、T-source representative glyph、K-source representative glyph と `kRSUnicode` property change が UTC CJK & Unihan Working Group と UTC Meeting \#187 を経て 2026-09-16 の Unicode Version 18.0 release に反映された、と2026-10-08版で記録している。一方、Meeting \#67 に残る G / UK / V / SAT の案件は、まだ IRG 側の検討・追加 evidence・member body response が必要である。

[`L2/26-099`](../documents/utc-l2-26-099.md) は、この接続を具体的な action item に分解する文書である。[IRG N2911](../documents/irg-n2911.md) / [IRG N2909](../documents/irg-n2909.md) の M66.10、M66.12、M66.13 などに基づき、[IRG N2916](../documents/irg-n2916.md)、[IRG N2927R](../documents/irg-n2927r.md)、[IRG N2930](../documents/irg-n2930.md) 由来の K / T / G source representative glyph changes、`kIRG_GSource` changes、`kRSUnicode` changes を Unihan database / code charts の更新として扱う。さらに WG2 \#73 の `WG2 N5354` Recommendation M73.02 は、その一部を ISO/IEC 10646 CD の CJK additions and changes に含めるよう勧告した。

### Horizontal extension の glyph 確認

[IRG N2939R](../documents/irg-n2939r.md) は、[IRG N2972](../documents/irg-n2972.md) の700字提案のうち5字に suggestions が寄せられ、TCA が会合で glyph を説明すると報告する。具体的な修正案や承認は記録しない。個別の確認事項は改訂報告で、提案全体の審議予定は [CJK Horizontal Extensions](cjk-horizontal-extensions.md) で追う。

### Meeting \#67 開始時の追加資料

2026-10-12版 agenda は [IRG N2976](../documents/irg-n2976.md) / [IRG N2977](../documents/irg-n2977.md) の glyph issues と、China の [IRG N2985](../documents/irg-n2985.md) / [IRG N2986](../documents/irg-n2986.md) を Section 9.1 に加える。具体的な修正案は [G-source Glyph and Source Reference Issues](g-source-glyph-and-reference-issues.md) で追う。

[IRG N2984](../documents/irg-n2984.md) / [IRG N2987](../documents/irg-n2987.md) の horizontal extension feedback は [CJK Horizontal Extensions](cjk-horizontal-extensions.md)、[IRG N2983](../documents/irg-n2983.md) の U+2EA07 調査は [IRG Disunified Ideographs](irg-disunified-ideographs.md) へ分ける。いずれも会合結果ではなく提出資料である。

### 初期 IRG との接続

[1993年の N013](../documents/irg-n013.md)は source code の誤りと、wrong shape / wrong quality を分けた。現在の source / glyph 保守と共通する問いは [初期 IRG 議論](early-irg-history.md)に整理する。N013 の各修正の反映時期と、[N2946](../documents/irg-n2946.md) M67.13–18 の別案件の disposition は分けて読む。

### 初期の source / 配置判断との比較

[1996年の S-column 統合](../events/irg-7-s-column-merge-into-g.md)は source column をまとめた当時の判断であり、現在の [SG-source 独立化](kirg-sgsource.md)と保守責任を比較する参照点になる。

## UTC \#189 への接続

[CJK & Unihan 勧告](../documents/utc-l2-26-238.md) §3 / §17〜19 が U+2BAD5 のsource replacement、G-source reference / glyph、T-source U+3097C の変更を扱う。IRGでの処置とUnicodeのversionへの反映は別の段階で追う。

UTC の189-C12〜C15は G-source の data / glyph と U+3097C の T-source glyph の更新を承認した。参照追加は [horizontal extensions の採択](../events/utc-189-cjk-horizontal-extensions.md)、個別修正は [UTC \#189 議事録草案](../documents/utc-l2-26-232.md) を参照。

## 2026年11月の U-source 提案

[L2/26-274 / IRG N3001](../documents/utc-l2-26-274.md) を [CJK Horizontal Extensions](cjk-horizontal-extensions.md) と接続する。Source references、glyphs、unification rationale を同じPDFで確認できる。

## 既存source standardsの公開

2026-10-30に [IRG N3007](../documents/irg-n3007.md) と [IRG N3008](../documents/irg-n3008.md) が公開された。GB/T 15564-1995とGB/T 16500-1998の原資料であり、UnihanのG-source references `GH` / `GE` を原規格へ遡る入口になる。掲載日を標準の制定日や新たなIRG採択日と取り違えない。

[IRG N3009R](../documents/irg-n3009.md) は T-source glyph 修正案の改訂版。[IRG \#68 agenda](../documents/irg-n2982.md) §9.1 から参照される。

## 関連文書

- [IRG N3009 / N3009R](../documents/irg-n3009.md) - T-source glyph 修正案。
- [IRG N2982](../documents/irg-n2982.md) - 第68回のsource / glyph issues入口。

- [L2/26-274 / IRG N3001](../documents/utc-l2-26-274.md) - U-source references / representative glyphs の追加案。

- [IRG N2989](../documents/irg-n2989.md) - UK が IRG N2918 の U+3062B / U+30C68 reference glyph changes へ条件付きで異議なしと回答する。

- [IRG N2988](../documents/irg-n2988.md) - Suisenn が G-source style に合わない6 glyphs の修正を China NB へ求める。

- [IRG N2929R2](../documents/irg-n2929r2.md) - China の GCW-source horizontal extension proposal の R2 revision。

- [IRG N2939R](../documents/irg-n2939r.md) - T-source horizontal extension に伴う glyph 確認事項。

- [IRG N2889R2](../documents/irg-n2889r2.md) - G-source glyph 修正への feedback。
- [IRG N2962R2](../documents/irg-n2962r2.md) / [IRG N2963R3](../documents/irg-n2963r3.md) - G-source glyph / reference 修正案への feedback。
- [IRG N2968](../documents/irg-n2968.md) - glyph 生成用 MetaHan project の情報報告。規格変更案ではない。
- [IRG N2970](../documents/irg-n2970.md) - V-source horizontal extension 提案。glyph 修正案件とは区別する。
- [IRG N2974](../documents/irg-n2974.md) - U+3097C の T-source glyph 変更提案。
- [J-source and JMJ Source Issues](j-source.md)
- [IRG Meeting \#67](../meetings/irg/irg-meeting-67.md)
- [IRG N891](../documents/irg-n891.md) - China Extension C1 submission。
- [IRG N1519](../documents/irg-n1519.md) - China CJK_D candidate evidence package。
- [IRG N2860](../documents/irg-n2860.md) - 25 T-source glyphs の revision request。
- [IRG N2861](../documents/irg-n2861.md) - `IRG N2860` への TCA response。
- [IRG N2911](../documents/irg-n2911.md) - Meeting \#66 miscellaneous editorial report。
- [IRG N2916](../documents/irg-n2916.md) - K-source U+2DB7C glyph correction。
- [IRG N2918](../documents/irg-n2918.md) - UK-source U+3062B / U+30C68 glyph issue。
- [IRG N2919R](../documents/irg-n2919r.md) - G-source glyph and source reference changes。
- [IRG N2923R](../documents/irg-n2923r.md) - G-source reference redesign and horizontal extension candidates。
- [IRG N2927R](../documents/irg-n2927r.md) - T-source U+2976E / U+20885 clarification。
- [IRG N2928](../documents/irg-n2928.md) - U+268A1 / U+268A2 V-source glyph enquiry。
- [IRG N2930](../documents/irg-n2930.md) - 3 G-source reference changes。
- [IRG N2953](../documents/irg-n2953.md) - `IRG N2928` follow-up evidence。
- [Unihan Database Maintenance](unihan-database-maintenance.md)
- [IRG Working Set 2024](irg-working-set-2024.md)
- [CJK Horizontal Extensions](cjk-horizontal-extensions.md)
- [kIRG_SGSource](kirg-sgsource.md)

## 関連トピック

- [G-source Glyph and Source Reference Issues](g-source-glyph-and-reference-issues.md)
- [T-source Representative Glyph Issues](t-source-representative-glyph-issues.md)
- [V-source Representative Glyph Issues](v-source-representative-glyph-issues.md)
- [Han Ideographic Scripts](../families/han-ideographic-scripts.md)

## 関連人物・組織

- [IRG](../people/irg.md)
- [China](../people/china.md)
- [TCA](../people/tca.md)
- [UK](../people/uk.md)
- [Vietnam](../people/vietnam.md)
- [SAT](../people/sat.md)
- [Ng Koon Hang](../people/ng-koon-hang.md)
- [Roy Wang](../people/roy-wang.md)
- [Kushim Jiang](../people/kushim-jiang.md)
- [Ma Shijie](../people/ma-shijie.md)
- [Lin Anning](../people/lin-anning.md)

## 出典

- `irg-n3009r` - <https://www.unicode.org/irg/docs/n3009r-TSourceGlyphIssues.pdf>（registry date: 2026-11-15）
- `irg-n2982` - <https://www.unicode.org/irg/docs/n2982-ScheduleAgenda.html>（registry date: 2026-11-10、Last Update: 2026-11-24）

- `utc-l2-26-274` / `irg-n3001` - <https://www.unicode.org/L2/L2026/26274-irgn3001-unicodehorizontalextension.pdf> / <https://www.unicode.org/irg/docs/n3001-UnicodeHorizontalExtension.pdf>（両registry date: 2026-11-10）

- `irg-n2974` - <https://www.unicode.org/irg/docs/n2974-TSourceGlyphIssue.pdf>

- `irg-n2889r2` - <https://www.unicode.org/irg/docs/n2889r2-IRGN2884-N2838-N2730Feedback.pdf>
- `irg-n2962r2` - <https://www.unicode.org/irg/docs/n2962r2-GSourceGlyphIssues.pdf>
- `irg-n2963r3` - <https://www.unicode.org/irg/docs/n2963r3-GSourceGlyphIssues.pdf>
- `irg-n2968` - <https://www.unicode.org/irg/docs/n2968-MetaHanWIP.pdf>
- `irg-n2970` - <https://www.unicode.org/irg/docs/n2970-VietnamHorizontalExtension.pdf>
- `irg-n2909` - <https://www.unicode.org/irg/docs/n2909-Recommendations.pdf>
- `irg-n891` - <https://www.unicode.org/irg/docs/n0891-China-ExtensionC1-sub.pdf>
- `irg-n1519` - <https://www.unicode.org/irg/docs/n1519-GSourceEvidenceExtensionD.pdf>
- `irg-n2860` - <https://www.unicode.org/irg/docs/n2860-TSourceGlyphIssues.pdf>
- `irg-n2861` - <https://www.unicode.org/irg/docs/n2861-IRGN2860Feedback.pdf>
- `irg-n2911` - <https://www.unicode.org/irg/docs/n2911-MiscEditorialReport.pdf>
- `irg-n2916` - <https://www.unicode.org/irg/docs/n2916-KSourceChange.pdf>
- `irg-n2918` - <https://www.unicode.org/irg/docs/n2918-UKSourceGlyphIssues.pdf>
- `irg-n2919r` - <https://www.unicode.org/irg/docs/n2919r-GSourceChanges.pdf>
- `irg-n2923r` - <https://www.unicode.org/irg/docs/n2923r-GSourceChanges.pdf>
- `irg-n2927r` - <https://www.unicode.org/irg/docs/n2927r-TSourceGlyphChanges.pdf>
- `irg-n2928` - <https://www.unicode.org/irg/docs/n2928-VSourceGlyphIssues.pdf>
- `irg-n2930` - <https://www.unicode.org/irg/docs/n2930-GSourceChanges.pdf>
- `irg-n2935` - <https://www.unicode.org/irg/docs/n2935-ScheduleAgenda.html>
- `irg-n2953` - <https://www.unicode.org/irg/docs/n2953-IRGN2928Followup.pdf>
- `irg-n2954` - <https://www.unicode.org/irg/docs/n2954-GSourceIssue.pdf>
- `irg-n2955` - <https://www.unicode.org/irg/docs/n2955-IRGN2954Feedback.pdf>
- `irg-n2956` - <https://www.unicode.org/irg/docs/n2956-GSourceIssues.pdf>
- `irg-n2957` - <https://www.unicode.org/irg/docs/n2957-IRGN2956Feedback.pdf>
- `irg-n2958` - <https://www.unicode.org/irg/docs/n2958-GSourceGlyphIssues.pdf>
- `irg-n2959` - <https://www.unicode.org/irg/docs/n2959-SSourceGlyphIssues.pdf>
- `irg-n2962` - <https://www.unicode.org/irg/docs/n2962-GSourceGlyphIssues.pdf>
- `utc-l2-26-099` - <https://www.unicode.org/L2/L2026/26099-cjk-unihan-wg-utc187.pdf>
- `wg2-n5354` - <https://www.unicode.org/wg2/docs/n5354-Mtg73-Paris-Recs-rev5.pdf>
- `irg-n2939r` - <https://www.unicode.org/irg/docs/n2939r-TCAActivityReport.pdf>
- `irg-n2972` - <https://www.unicode.org/irg/docs/n2972-TCAHorizontalExtension.pdf>
- `irg-n2976` - <https://www.unicode.org/irg/docs/n2976-GSourceGlyphIssue.pdf>
- `irg-n2977` - <https://www.unicode.org/irg/docs/n2977-GlyphIssues.pdf>
- `irg-n2984` - <https://www.unicode.org/irg/docs/n2984-IRGN2929RFeedback.pdf>
- `irg-n2985` - <https://www.unicode.org/irg/docs/n2985-IRGN2954-N2955Feedback.pdf>
- `irg-n2986` - <https://www.unicode.org/irg/docs/n2986-IRGN2956Feedback.pdf>
- `irg-n2987` - <https://www.unicode.org/irg/docs/n2987-IRGN2984Feedback.pdf>
- `irg-n2983` - <https://www.unicode.org/irg/docs/n2983-FurtherResearch2EA07.pdf>
- `irg-n2929r2` - <https://www.unicode.org/irg/docs/n2929r2-ChinaHorizontalExtension.pdf>
- `irg-n2988` - <https://www.unicode.org/irg/docs/n2988-GSourceGlyphIssues.pdf>
- `irg-n2989` - <https://www.unicode.org/irg/docs/n2989-IRGN2918Feedback.pdf>
- `irg-n013` - <https://www.unicode.org/irg/docs/n0013-ErrorReport.pdf>（registry date: 1993-10-04）
- `irg-n2946` - <https://www.unicode.org/irg/docs/n2946-Recommendations.pdf>（registry date: 2026-10-15）
- `utc-l2-26-238` - <https://www.unicode.org/L2/L2026/26238-cjk-unihan-wg-utc189.pdf>（registry date: 2026-10-19）
- `irg-n3007` - <https://www.unicode.org/irg/docs/n3007-GBT-15564.pdf>
- `irg-n3008` - <https://www.unicode.org/irg/docs/n3008-GBT-16500.pdf>
