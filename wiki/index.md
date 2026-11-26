---
okf_version: "0.1"
---

# Unicode LLM Wiki

この wiki は UTC、WG2、IRG の公開文書を読み、Unicode 標準化の議論を後から辿るための OKF bundle です。

## Start Here

- [Topics](topics/) - script、block、property、proposal、論点ごとの完全な一覧
- [Documents](documents/) - registry・年別に整理した重要文書の要約
- [Events](events/) - 勧告、action item、状態変更などの canonical summary
- [Meetings](meetings/) - UTC / WG2 / IRG 会合単位のagenda・決定・追跡事項
- [Families](families/) - 関連topicを束ねる横断synthesis
- [People](people/) - 人物、組織、member body

## Current Focus

- [IRG Meeting \#68](meetings/irg/irg-meeting-68.md) - 2026-11-24版 agenda、WS2024 Version 6.0、T-source改訂案への入口。

- [U-source horizontal extension 66文字案](documents/utc-l2-26-274.md) - 2026-11-10提出。添付data、unification の根拠、74文字案との関係を追う。

- [UTC Meeting \#189](meetings/utc/utc-meeting-189.md) - 公開議事録草案と Unicode 19.0 の主要決定。
- [UTC \#190 feedback](documents/pri-561.md)、[UAX \#15 review](documents/pri-562.md)、[UAX \#41 review](documents/pri-563.md) - いずれも2026-12-30締切。

- [Early IRG History (1993–1996)](topics/early-irg-history.md) - 1993年の設立案から1996年の第7回・WG2第31回へ。source column、構成記法、配置判断を現在と比較。

- [kZVariant](topics/kzvariant.md) - Unicode 12.0→13.0 の全面見直し、関連提案と正式データの削除例。

- [Ideographic Variation Database](topics/ideographic-variation-database.md) - 全10版の登録履歴、6 collections、UTS \#37 と関連 PRI。
- [Unicode 18.0 Change Sources](topics/unicode-18-change-sources.md) - UTC \#188 release authorization と2026-09-16 publicationを追う中心topic。
- [UTC Meeting \#188](meetings/utc/utc-meeting-188.md) - Unicode 18.0 finalization、Unicode 19.0 pipeline、property / CJK decisions。
- [IRG Meeting \#67](meetings/irg/irg-meeting-67.md) - 2026-10-15 の正式勧告、horizontal extensions と WS2024 次版 review を追う。
- [ISO/IEC 10646 Edition and Code Charts](topics/iso-10646-edition-and-code-charts.md) - 7th edition DISとAmendment 1 projectの進行状況。
- [Small Seal Script](topics/small-seal-script.md) - 7th edition pipelineに入ったSmall Seal repertoire、source model、glyph corrections。
- [CJKV Components](topics/cjkv-components.md) - Components-A/Bのfuture-version encodingとvariant / unification policy。
- [Script Encoding Pipeline](topics/script-encoding-pipeline.md) - UTC \#189へのSEW勧告と、新script・文字追加・community支援案を追う。

完全な55 topicは [Topics index](topics/index.md) を参照してください。

## Current Decisions and Milestones

- [UTC \#189 Unicode 19.0の工程・repertoire承認](events/utc-189-unicode-19-plan-and-repertoire.md) - 2027年の公開工程、3 scriptとその他の追加。
- [UTC \#189 emoji採択](events/utc-189-emoji-19-repertoire.md) - 絵文字4文字と方向付き ZWJ sequence。
- [UTC \#189 CJK horizontal extensions採択](events/utc-189-cjk-horizontal-extensions.md) - G / T / UK / U の4件。
- [Finite automata採択](events/utc-189-finite-automata-approval.md) と [UTS \#61公開承認](events/utc-189-uts61-publication-approval.md)。
- [PRI \#523・\#555・\#556のreview終了](events/utc-189-pri-523-555-556-review-closures.md) - UTS \#61の公開予定と、一般feedbackの次会合への移行。

- [UTC \#189 暫定割当](events/utc-189-script-provisional-assignments.md) - Maya / N’ti / Ndiko Jonam / Kore Sebeli。

- [IRG \#67 horizontal extension dispositions](events/irg-67-horizontal-extension-dispositions.md) - 4 body の受入勧告と Vietnam の継続 review。
- [IRG \#67 WS2024 Version 6.0 schedule](events/irg-67-ws2024-version6-review-schedule.md) - 次版作成、ORT review、次期提出準備。

- [TCA U+2403D source replacement](events/irg-67-tca-u2403d-source-replacement.md) - IRG \#67 の討議を受けた提出案の差替え。正式 acceptance と区別する。

- [IVD 2026-08-03 Moji_Joho registration](events/ivd-2026-08-03-moji-joho-registration.md) - PRI \#546 review 後の IVS 追加登録と正式データ。

- [UTC \#188 Unicode 18.0 release authorization](events/utc-188-unicode-18-release-authorization.md) - Unicode 18.0 と同期 UTS の releaseを承認。
- [WG2 M73.01 Small Seal CD4 disposition](events/wg2-m73-01-small-seal-cd4-disposition.md) - Small Seal names、properties、glyph correctionsをCD.4 dispositionへ反映。
- [IRG M66.17 CJKV Components forward to WG2](events/irg-m66-17-cjkv-components-forward-to-wg2.md) - Components-A/BをWG2へforward。
- [IRG M66.16 kIRG_SGSource establishment](events/irg-m66-16-kirg-sgsource-establishment.md) - Singapore source propertyの独立。
- [UTC \#187 UAX \#45 FutureWS additions](events/utc-187-uax45-futurews-additions.md) - 追加ideographsをFutureWS recordsへ送る勧告。

## Browse by Family

- [Han Ideographic Scripts](families/han-ideographic-scripts.md) - Han / ideographic scripts、source data、components、indexing rules。
- [Emoji](families/emoji.md) - repertoire、UTS \#51、ESR intake、CLDR、interoperability。
- [Script and Notation Proposals](families/script-and-notation-proposals.md) - script proposals、historic / technical symbols、notation characters。
- [Text Model and Core Specification](families/text-model-and-core-specification.md) - text model、core guidance、UTR / UTS、publication flow。

## Source Entry Points

- [UTC Document Register](https://www.unicode.org/L2/L-curdoc.htm)
- [WG2 Current Documents](https://www.unicode.org/wg2/WG2-curdoc.html)
- [IRG Current Documents](https://www.unicode.org/irg/IRG-curdoc.html)
- [Unicode Public Review Issues](https://www.unicode.org/review/)
