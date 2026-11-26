---
type: Topic
title: CJK Horizontal Extensions
description: 既存 CJK Unified Ideographs に JMJ / G / UK / U / V source data を追加する horizontal extension 提案。
slug: cjk-horizontal-extensions
bodies: [IRG, WG2, UTC]
documents: [wg2-n5221, irg-n2721, irg-n2722, irg-n2369r, utc-l2-24-012, irg-n2909, irg-n2923r, irg-n2929, irg-n2929r, irg-n2935, irg-n2936, irg-n2945, irg-n2960, utc-l2-26-147, irg-n2970, irg-n2972, pri-546, irg-n2939r, irg-n2943, irg-n2983, irg-n2984, irg-n2987, irg-n2929r2, irg-n2972r, irg-n080, irg-n131, irg-n2946, utc-l2-26-238, utc-l2-26-274, irg-n2982, utc-l2-26-232]
topics: [irg-disunified-ideographs, jmj-horizontal-extension-review-path, uax45-u-source-ideographs, irg-source-data-and-representative-glyphs, unihan-data-format-and-property-syntax, ideographic-variation-database, early-irg-history]
status: active
tags: [irg, cjk, horizontal-extension, source-data]
events: [ivd-2026-08-03-moji-joho-registration, irg-67-tca-u2403d-source-replacement, irg-2-extension-terminology-and-v-column, irg-67-horizontal-extension-dispositions, utc-189-cjk-horizontal-extensions]
timestamp: "2026-10-10T00:00:00+09:00"
meetings: [irg-meeting-67, utc-meeting-189, irg-meeting-68]
---

# CJK Horizontal Extensions

## 概要

CJK horizontal extension は、既に encoded されている CJK Unified Ideographs に対して、member body source の source reference と representative glyph を追加する作業である。新しい code point を追加する proposal ではなく、既存文字への source data / glyph data の追加・更新として扱われる。

近年の例には、Japan NB の JMJ references、China の `G-source` 9,178 characters、UK の 2 characters、UTC の `U-source` 改訂版74 characters、Vietnam の V-source 9,263 references がある。TCA は [IRG N2972](../documents/irg-n2972.md) で700件の T-source references を提案した。大規模 source addition は、source owner の review、representative glyph、Unihan source property maintenance に接続する。

2026-11-10提出の [L2/26-274 / IRG N3001](../documents/utc-l2-26-274.md) は66文字の U-source 案。内容は同文書の要約、IRG \#67 の disposition は [IRG \#67 horizontal extension event](../events/irg-67-horizontal-extension-dispositions.md)を参照する。従来の提案・agenda 各行はその時点の記録として残す。

## 経緯

| 年月 | Body | 文書 | できごと |
| --- | --- | --- | --- |
| 2019-05 | IRG / WG2 | [IRG N2369R](../documents/irg-n2369r.md) / [WG2 N5085](../documents/irg-n2369r.md) | UAX \#45 にあるが U-source identifiers を欠く encoded ideographs へ U-source references を付ける precedent。 |
| 2023-04 | WG2 | [WG2 N5221](../documents/wg2-n5221.md) | Japan NB が MOJI-JOHO-KIBAN IDEOGRAPHS-2018 の JMJ references を J-column へ追加する large horizontal extension request を提出。 |
| 2024-01 | UTC | [L2/24-012](../documents/utc-l2-24-012.md) | CJK & Unihan Group が U+3150D へ UTC-00420 を `kIRG_USource` として追加する U-source horizontal extension を勧告した。 |
| 2024-09 | IRG / WG2 | [IRG N2721](../documents/irg-n2721.md) / [WG2 N5284](../documents/irg-n2721.md) | IRG Convenor が、[WG2 N5221](../documents/wg2-n5221.md) 規模の horizontal extension は IRG review に向くとして Japan の IRG active participation を求めた。 |
| 2024-09 | IRG | [IRG N2722](../documents/irg-n2722.md) | JMJ horizontal extension 後の source reference / glyph correspondence issue を指摘。 |
| 2026-03 | IRG | [IRG N2929](../documents/irg-n2929.md) | China が 9156 characters の `G-source` horizontal extension を提出。source は `GCW-Source`。 |
| 2026-09-30 | IRG | [IRG N2929R](../documents/irg-n2929r.md) | China が提案を9,178 characters に改訂した。 |
| 2026-09-30 | IRG | [IRG N2936](../documents/irg-n2936.md) | China が未符号化候補7,000字超、次期 WS2027 quota の見込み、G-source 改訂版提出を activity report で報告した。 |
| 2026-03 | IRG | [IRG N2923R](../documents/irg-n2923r.md) | Dong Wenjie が GGH-source 6 characters と GXC-source 3 characters の horizontal extension candidates を Appendix B に示した。 |
| 2026-03 | IRG | [IRG N2909](../documents/irg-n2909.md) | M66.09 が [IRG N2929](../documents/irg-n2929.md) の review と revised document [IRG N2929R](../documents/irg-n2929r.md) の準備を action item 化。 |
| 2026-06 | IRG | [IRG N2960](../documents/irg-n2960.md) | UK が WS2024 review で既存 CJK Unified Ideographs に unified された 2 characters の horizontal extension を提案。 |
| 2026-07 | PRI | [PRI \#546](../documents/pri-546.md) | JMJ horizontal extension 後の Moji Jōhō Kiban code point 対応更新を受け、Moji_Joho IVD collection への 8 IVS 追加登録が review に出た。 |
| 2026-08-03 | IVD Registrar | [IVD 2026-08-03](../events/ivd-2026-08-03-moji-joho-registration.md) | PRI \#546 review 後の登録完了。正式データと使用非推奨の扱いは event を参照。 |
| 2026-07/08 | IRG / UTC | [IRG N2961R2 / L2/26-147R2](../documents/utc-l2-26-147.md) | UTC が初版40文字を改訂し、74 CJK Unified Ideographs への `kIRG_USource` value と representative glyph 追加を提案。 |
| 2026-09 | IRG | [IRG N2970](../documents/irg-n2970.md) | Vietnam が既存 ideographs への9,263件の V-source references 追加を提案。 |
| 2026-09-29 | IRG | [IRG N2972](../documents/irg-n2972.md) | TCA が人名資料と CNS 11643 Web から700件を選び、既存 Extension B ideographs への T-source extension を提案した。 |
| 2026-10-08 | IRG | [IRG N2935](../documents/irg-n2935.md) | Section 8.1 を N2929R / 9,178字へ更新し、Section 8.5 に N2972 / T-source 700字を追加した。審議予定であり採択ではない。 |
| 2026-10-11 | IRG | [IRG N2943](../documents/irg-n2943.md) | UK が N2960 の作業と次期 Working Set 約1,000字の準備状況を報告した。 |
| 2026-10-11/12 | IRG | [IRG N2984](../documents/irg-n2984.md), [IRG N2987](../documents/irg-n2987.md) | N2929R の glyph normalization への feedback と回答。U+217B2 / U+28545 の修正意向を示した。 |
| 2026-10-12 | IRG / UTC | [IRG N2929R2](../documents/irg-n2929r2.md)、[IRG N2961R3](../documents/utc-l2-26-147.md) | 提案総数を維持する改訂版を登録。 |
| 2026-10-12 | TCA / IRG | [source replacement](../events/irg-67-tca-u2403d-source-replacement.md) | No.420 の変更記録は canonical event を参照。 |
| 2026-11-10 | UTC / IRG | [L2/26-274 / IRG N3001](../documents/utc-l2-26-274.md) | 66文字の U-source horizontal extension を提出。 |

## 主な論点

### 会期中の改訂版

現在読む提出案は [China N2929R2](../documents/irg-n2929r2.md)、[U-source N2961R3](../documents/utc-l2-26-147.md)、[TCA N2972R](../documents/irg-n2972r.md)。R2 / R3 / R はいずれも総数を維持する。TCA の変更の意味は [source replacement event](../events/irg-67-tca-u2403d-source-replacement.md)、討議進捗は [IRG N2935](../documents/irg-n2935.md) から確認する。

### JMJ horizontal extension

[WG2 N5221](../documents/wg2-n5221.md) は、MOJI-JOHO-KIBAN IDEOGRAPHS-2018 に関係する JMJ references を ISO/IEC 10646 の J-source column へ追加する proposal である。registry subject は 36,422 horizontal extensions とし、関連 chart PDF が別リンクで提供された。

[IRG N2721](../documents/irg-n2721.md) / `WG2 N5284` は、同規模の horizontal extension は WG2 より IRG に提出し、CJK experts が早い段階で review するべきだったと位置づける。詳細な review path は [JMJ Horizontal Extension Review Path](jmj-horizontal-extension-review-path.md) に分ける。

[PRI \#546](../documents/pri-546.md) は、JMJ horizontal extension の取り込み後に Moji Jōhō Kiban database 側の code point 対応が更新され、Moji_Joho IVD collection の sequence registration が follow-up になった例である。後続の[IVD 2026-08-03 登録完了](../events/ivd-2026-08-03-moji-joho-registration.md)は、source reference addition が IVD collection maintenance に波及した結果として読む。

### G-source 9,156 から 9,178 characters への改訂

[IRG N2929](../documents/irg-n2929.md) の初版は、中国の official geographical names、personal names、philological monographs、dictionaries、periodicals、local gazetteers などを根拠に、G-source reference を持たない9,156 encoded characters へ `GCW-Source` を追加する提案だった。改訂版 [IRG N2929R](../documents/irg-n2929r.md) は9,178字を対象とし、内訳を URO 21、Extension A 168、Extension B 3061、Extension C 421、Extension D 27、Extension E 377、Extension F 2795、Extension G 1537、Extension H 366、Extension J 405 とする。

[IRG N2909](../documents/irg-n2909.md) の M66.09 は、IRG experts が 2026-08-28 までに feedback を送り、China が 2026-09-25 までに revised document を出す schedule を置いた。[IRG N2935](../documents/irg-n2935.md) の2026-10-14版は改訂版 N2929R2 を Section 8.1 に掲載する。後続の正式勧告は [IRG \#67 disposition event](../events/irg-67-horizontal-extension-dispositions.md)を参照する。

[IRG N2923R](../documents/irg-n2923r.md) Appendix B は、GGH-source 6 characters と GXC-source 3 characters を horizontal extension candidates として示す。IRG Meeting \#66 editorial report は、China がこれらを separate proposal にするか、`IRG N2929R` に merge することを検討するよう求めた。

### G-source glyph normalization feedback

[IRG N2984](../documents/irg-n2984.md) は N2929R の15字と追加 U+28123 を点検し、新字形、historical evidence、人名用 font の優先順位を問う。[IRG N2987](../documents/irg-n2987.md) は U+217B2 と U+28545 の修正意向を示す一方、特定の normalization standard への一律追従には同意せず、実際の使用や関連字との一貫性を説明する。回答だけから改訂版への反映完了を推定しない。IRG の受入勧告は後続の [disposition event](../events/irg-67-horizontal-extension-dispositions.md)に記録する。

U+2EA07 の問題は [IRG N2983](../documents/irg-n2983.md) に分けられ、source addition が既存 unification の再検討に波及する例となる。詳細は [IRG Disunified Ideographs](irg-disunified-ideographs.md) を参照する。

### UK horizontal extension

[IRG N2960](../documents/irg-n2960.md) は、WS2024 review の過程で既存 ideograph に unified された UK source characters 2件を horizontal extension する提案である。対象は Extension F の U+2D0E7 と U+2D3EB。特に U+2D3EB は UK glyph と UCS glyph の radical / total stroke count が異なるため、code chart と Unihan database のどちらに差異を反映するかが論点として残る。

[IRG N2943](../documents/irg-n2943.md) は N2960 に至る作業を報告し、次期 Working Set の約1,000字の準備を別項目として扱う。

### U-source horizontal extension

2026-11-10の提出案は [L2/26-274 / IRG N3001](../documents/utc-l2-26-274.md)。対象文字・添付data・UCV \#277 の論点は同文書の要約を参照する。

[IRG N2961R3 / L2/26-147R3](../documents/utc-l2-26-147.md) は、UTC が URO、Extensions A through C、Extensions E through J にまたがる74 CJK Unified Ideographs へ `kIRG_USource` property values と U-source representative glyphs を追加する改訂提案である。source-specific notes では UCV number や ad hoc unification への参照が示されており、horizontal extension と [IRG Indexing Rules](irg-indexing-rules.md) が接続している。

[IRG N2369R](../documents/irg-n2369r.md) / `WG2 N5085` は、2019 年の U-source horizontal extension precedent である。[L2/24-012](../documents/utc-l2-24-012.md) の U+3150D / UTC-00420 追加は小規模な同型作業で、UAX \#45 にある encoded ideographs へ U-source identifiers を付ける点で、2026 年の `IRG N2961` と同じ type の作業として読める。

### V-source horizontal extension

[IRG N2970](../documents/irg-n2970.md) は Vietnam が9,263件の V-source references を既存 ideographs に追加する提案である。Hán-Nôm 資料の略号、quốc ngữ の読み、出典ページを各文字に付ける。後続の [M67.12 disposition](../events/irg-67-horizontal-extension-dispositions.md)は ORT review と次回改訂を求めており、追加済みの Unihan data と区別する。

[IRG N2945](../documents/irg-n2945.md) は、この 9,263 件を Vietnamese documents での使用と読みを資料化しやすい範囲として説明し、NomNaTong-Regular font の数百 glyph を修正したと報告する。追加提案の可能性も示すが、件数や受理は未定である。

### T-source horizontal extension

[IRG N2972](../documents/irg-n2972.md) は、TCA が household registration の人名文字と CNS 11643 Web を根拠に700件の T-source references と glyphs を既存 Extension B code points に追加する proposal である。2026-10-12版 agenda の Section 8.5 に審議予定として掲載された。[IRG N2939R](../documents/irg-n2939r.md) は U+203A6、U+23E25、U+2403D、U+23CFE、U+25337 の glyph を説明する予定を補う。提案、agenda、会合後の採否は別々に扱う。

### 初期 IRG との接続

[1994年の拡張方式と V-column](../events/irg-2-extension-terminology-and-v-column.md)は、既存表の column 追加と新規 code positions を区別する歴史的な比較点である。現在は既存 source column 内への references / glyphs 追加も含むため、当時の定義を現行手続へ直結しない。[初期 IRG 議論](early-irg-history.md)に対照表を置く。

## UTC \#189 への接続

[CJK & Unihan 勧告](../documents/utc-l2-26-238.md) §13〜16を受けた会合決定は [UTC の採択](../events/utc-189-cjk-horizontal-extensions.md) へ。公開データへの反映は Unicode 19.0 の版ごとに確認する。

## IRG \#68 agendaへの接続

[N2982](../documents/irg-n2982.md) §4はIRG \#67の受入勧告後のCurrent Status、§8はVietnam案とUTCの66文字案を掲載する。Unicode 19.0 Alpha Reviewへの反映見込みと継続reviewの読み取りは同文書の要約へ。

## 関連文書

- [L2/26-274 / IRG N3001](../documents/utc-l2-26-274.md) - 2026年11月の66文字案。

- [IRG N2972R](../documents/irg-n2972r.md) - TCA が Extension B の700字に対する T-source horizontal extension proposal を改訂する。

- [IRG N2929R2](../documents/irg-n2929r2.md) - China の GCW-source horizontal extension proposal の R2 revision。

- [IRG \#67 TCA U+2403D source replacement](../events/irg-67-tca-u2403d-source-replacement.md) - TCA の source / glyph 差替えの経緯。

- [IRG N2939R](../documents/irg-n2939r.md) - TCA Activity Report (IRG Meeting \#67)。

- [JMJ Horizontal Extension Review Path](jmj-horizontal-extension-review-path.md)
- [J-source and JMJ Source Issues](j-source.md)
- [WG2 N5221](../documents/wg2-n5221.md)
- [IRG N2721](../documents/irg-n2721.md)
- [IRG N2722](../documents/irg-n2722.md)
- [L2/24-012](../documents/utc-l2-24-012.md)
- [IRG Meeting \#67](../meetings/irg/irg-meeting-67.md)
- [IRG N2929](../documents/irg-n2929.md)
- [IRG N2929R](../documents/irg-n2929r.md) - revised G-source proposal for 9,178 characters。
- [IRG N2936](../documents/irg-n2936.md) - China activity report to Meeting \#67。
- [IRG N2923R](../documents/irg-n2923r.md)
- [IRG N2960](../documents/irg-n2960.md)
- [IRG N2970](../documents/irg-n2970.md)
- [IRG N2945](../documents/irg-n2945.md) - Vietnam activity report。
- [IRG N2972](../documents/irg-n2972.md) - T-source horizontal extension for 700 characters。
- [PRI \#546](../documents/pri-546.md)
- [IRG Working Set 2024](irg-working-set-2024.md)
- [IRG Source Data and Representative Glyphs](irg-source-data-and-representative-glyphs.md)
- [UAX \#45 / U-Source Ideographs](uax45-u-source-ideographs.md)

- [IRG N2943](../documents/irg-n2943.md) - UK Activity Report (IRG Meeting \#67)。
- [IRG N2983](../documents/irg-n2983.md) - Some Further Research on U+2EA07。
- [IRG N2984](../documents/irg-n2984.md) - Feedback on IRG N2929R。
- [IRG N2987](../documents/irg-n2987.md) - Feedback to IRG N2984。

## 関連トピック

- [Ideographic Variation Database](ideographic-variation-database.md)
- [Han Ideographic Scripts](../families/han-ideographic-scripts.md)
- [JMJ Horizontal Extension Review Path](jmj-horizontal-extension-review-path.md)
- [UAX \#45 / U-Source Ideographs](uax45-u-source-ideographs.md)
- [Unihan Data Format and Property Syntax](unihan-data-format-and-property-syntax.md)

## 関連人物・組織

- [Japan](../people/japan.md)
- [China](../people/china.md)
- [UK](../people/uk.md)
- [UTC](../people/utc.md)

## 出典

- `irg-n2982` - <https://www.unicode.org/irg/docs/n2982-ScheduleAgenda.html>（registry date: 2026-11-10、Last Update: 2026-11-24）

- `utc-l2-26-274` / `irg-n3001` - <https://www.unicode.org/L2/L2026/26274-irgn3001-unicodehorizontalextension.pdf> / <https://www.unicode.org/irg/docs/n3001-UnicodeHorizontalExtension.pdf>（両registry date: 2026-11-10）

- `irg-n2929r` - <https://www.unicode.org/irg/docs/n2929r-ChinaHorizontalExtension.pdf>
- `irg-n2936` - <https://www.unicode.org/irg/docs/n2936-ChinaActivityReport.pdf>
- `irg-n2972` - <https://www.unicode.org/irg/docs/n2972-TCAHorizontalExtension.pdf>
- `irg-n2945` - <https://www.unicode.org/irg/docs/n2945-VietnamActivityReport.pdf>

- `wg2-n5221` - <https://www.unicode.org/wg2/docs/n5221-JNB_contribution_2304.pdf>
- `irg-n2721` - <https://www.unicode.org/irg/docs/n2721-JapanIRGParticipation.pdf>
- `irg-n2722` - <https://www.unicode.org/irg/docs/n2722-JSourceIssues.pdf>
- `utc-l2-24-012` - <https://www.unicode.org/L2/L2024/24012-cjk-unihan-group-utc178.pdf>
- `irg-n2909` - <https://www.unicode.org/irg/docs/n2909-Recommendations.pdf>
- `irg-n2929` - <https://www.unicode.org/irg/docs/n2929-ChinaHorizontalExtension.pdf>
- `irg-n2923r` - <https://www.unicode.org/irg/docs/n2923r-GSourceChanges.pdf>
- `irg-n2935` - <https://www.unicode.org/irg/docs/n2935-ScheduleAgenda.html>
- `irg-n2960` - <https://www.unicode.org/irg/docs/n2960-UKHorizontalExtension.pdf>
- `irg-n2961` - <https://www.unicode.org/irg/docs/n2961-UnicodeHorizontalExtension.pdf>
- `irg-n2369r` - <https://www.unicode.org/irg/docs/n2369r-UnicodeHorizontalExtension.pdf>
- `utc-l2-26-147` - <https://www.unicode.org/L2/L2026/26147-irgn2961-unicodehorizontalextension.pdf>
- `pri-546` - <https://www.unicode.org/ivd/pri/pri546/>
- `irg-n2939r` - <https://www.unicode.org/irg/docs/n2939r-TCAActivityReport.pdf>
- `irg-n2943` - <https://www.unicode.org/irg/docs/n2943-UKActivityReport.pdf>
- `irg-n2983` - <https://www.unicode.org/irg/docs/n2983-FurtherResearch2EA07.pdf>
- `irg-n2984` - <https://www.unicode.org/irg/docs/n2984-IRGN2929RFeedback.pdf>
- `irg-n2987` - <https://www.unicode.org/irg/docs/n2987-IRGN2984Feedback.pdf>
- `irg-n2929r2` - <https://www.unicode.org/irg/docs/n2929r2-ChinaHorizontalExtension.pdf>
- `irg-n2972r` - <https://www.unicode.org/irg/docs/n2972r-TCAHorizontalExtension.pdf>
- `irg-n080` - <https://www.unicode.org/irg/docs/n0080-Resolutions.pdf>（registry date: 1994-03-16）
- `irg-n131` - <https://www.unicode.org/irg/docs/n0131-Resolutions.pdf>（registry date: 1994-09-02）
- `irg-n2946` - <https://www.unicode.org/irg/docs/n2946-Recommendations.pdf>（registry date: 2026-10-15）
- `utc-l2-26-238` - <https://www.unicode.org/L2/L2026/26238-cjk-unihan-wg-utc189.pdf>（registry date: 2026-10-19）
