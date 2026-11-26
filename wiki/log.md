# Wiki Log

このファイルは OKF bundle の作業ログです。新しい日付を上に置き、各日付の下に flat list で entries を追記します。

## 2026-11-26

- **Catalog** - UTC / WG2 / IRG / PRI の最新 register を同期。`L2/26-232` の公開、`IRG N3006` の日付更新、`IRG N3009R` と `PRI #562` / `#563` の追加を反映。IRG の閉じタグが省かれたリンクも取り込めるようパーサーを修正し、過去 entries を保持した。
- **UTC** - [L2/26-232](documents/utc-l2-26-232.md) の公開議事録草案を要約し、[第189回会合](meetings/utc/utc-meeting-189.md) と Unicode 19.0 の工程、script、emoji、CJK horizontal extensions、finite automata、UTS \#61 の6件の決定を接続した。
- **PRI** - [\#562](documents/pri-562.md) と [\#563](documents/pri-563.md) を精読。UAX \#15 の buffer 条件に関する action item と現行草案との差、および UAX \#41 の Revision 表示と URL の不一致を記録した。
- **IRG** - [N2982 agenda](documents/irg-n2982.md) の2026-11-24版、[N3009R](documents/irg-n3009.md) の拓本と字形比較を反映。N3001の IRG 配布版と UTC 版は同一の PDF。N2979 / N2980 / N3002〜N3005 の登録先は再確認時に HTTP 404 だった。

## 2026-11-13

- **Catalog** - UTC / WG2 / IRG / PRIの最新registerを再取得し、続けてIRG Register-2751を指定同期。IRG N2978 / N2981 / N2982の日付を2026-10-20 / 2026-10-22 / 2026-11-10へ更新し、250行のregister_urlを固定archiveへ移した。IRG全3052件と過去revisionを保持した。
- **Digest** - [IRG N2978](documents/irg-n2978.md)、[N2981](documents/irg-n2981.md)、[N2982](documents/irg-n2982.md)、[N3009](documents/irg-n3009.md)を追加。[IRG Meeting \#68](meetings/irg/irg-meeting-68.md)を作成し、UCV / NUCV、WS2024、horizontal extensions、source / glyph、会議運営、提出者・組織・既存eventsへ接続した。
- **Source status** - N3009はRegistryでunposted / URL空欄のままだが、N2982 §9.1のリンクから3ページの公開PDFを取得できた。掲載状態の不一致を本文に記録し、U+31D74 / U+28DB3と条件付きmetadata変更を画像で照合した。First Callとagendaの実施日・終了時刻の違いも保持した。
- **Follow-up** - N2981 / N2982とN3009の本文取得待ちノート、U+3097Cのgroup disposition未確認ノートを解消。N2979 / N2980 / N3002〜N3005は2026-11-13の再取得でHTTP 404であり、残る確認先を近接ノートに記録した。

## 2026-11-12

- **Catalog** - UTC / WG2 / IRG / PRI の最新registerを再取得。UTCに `L2/26-274` を追加。WG2の `N5352` のsource表記と `N5370` の公開・表題・source・日付・URLを更新。IRGの `N3001` の日付を更新し、未公開予約枠 `N3011`〜`N3020` を追加。既存entryは全件保持し、PRIの目録差分はなかった。
- **Digest** - [L2/26-274 / IRG N3001](documents/utc-l2-26-274.md) をcanonicalな1ページで追加。PDF本文・添付dataの66行・block別件数を照合し、既存74文字案とのcode point重複がないことを確認。UCV \#277の適用拡張、UAX \#45、source / glyph、UTCの関連ページとroot / 文書indexへ接続した。
- **Registry identity** - 新たに掲載された WG2 N5370 は既存 [IRG N2946](documents/irg-n2946.md) と同一PDFであることを確認し、既存aliasを保持してWG2出典URLを追加。Registryの「\#66」と表紙の「\#67」の不一致を文書・会合ページに反映した。
- **Fetch / review** - 3つの公開PDFを非Git cacheへ取得し、表紙・unification notesを画像照合。IRG N3002〜N3005は2026-11-12の再取得でもHTTP 404であり、後続確認を新文書の編集ノートに記録した。

## 2026-11-03

- **Tools / wiki**: 7ページのfrontmatterで `#` の前に混入したMarkdown用バックスラッシュを9行から除去。簡易パーサー・serializerを廃止してfrontmatter全体の読み書きをPyYAMLへ移し、不正なescape・重複keyを検出する。日付等のscalarは従来どおり文字列として保持し、block list・複数行文字列にも対応した。
- **Catalog**: 4 registryの最新registerを同期し、過去entryの削除なし。UTCに `L2/26-145R4` / `237R` / `241R` を追加し、`226` / `242` の公開を反映。IRGは `N3006` の日付、`N3007` / `N3008` の公開、`N3009` の表題・source・日付を更新。PRIは `#523` / `#555` / `#556` をresolvedへ、`#510` / `#533` / `#557`〜`#560` のdeadlineを2026-12-30へ更新し、`#561` を追加した。
- **Digest**: [L2/26-226](documents/utc-l2-26-226.md) UTS \#61 snapshot、[L2/26-242](documents/utc-l2-26-242.md) SEI report、[IRG N3007](documents/irg-n3007.md) / [N3008](documents/irg-n3008.md) のGB/T原規格、[PRI \#561](documents/pri-561.md) の5文書ページを追加。[PRI \#510](documents/utc-l2-25-100.md) / [\#523](documents/utc-l2-26-111.md) は既存canonical pageのaliasesを維持してreview状況を更新。IRG掲載日と1995 / 1998年制定の原規格を分け、111文字・3,778文字とGH / GE source対応を照合した。
- **Revision**: MayaをVersion 1.81へ更新し、既存numeralsのScript値について本文とdata案の不一致を記録。ESRの新文字4件＋directional ZWJ sequenceを [canonical event](events/esr-189-four-characters-directional-zwj-recommendations.md) に整理。RMGは具体的な2,075文字の集計と旧2,090の脚注等の不一致を保持した。revisionは既存canonical pageのaliasesへ追加した。
- **PRI**: [review終了event](events/utc-189-pri-523-555-556-review-closures.md) を追加。UTS \#61の公開予定と現行Draft、PRI \#555のClosedと正式採用記録の不在を区別した。UTR \#25 draft 5、UAX \#38 draft 4、UAX \#50 draft 2と延長deadlineを既存review・topicへ反映した。
- **Wiki**: UTC \#189を開催前の案内から改訂資料・SEI・review終了の入口へ更新し、`awaiting-minutes` とした。関連topic・5 emoji proposals・root index・生成indexを接続し、継続中の編集ノートを保持・更新した。
- **Fetch / review**: 公開PDF・PRI・現行HTMLを非Git cacheへ取得し、Maya表紙・property data、ESR勧告表、RMG集計、GB/T原規格を画像照合。IRG N3001〜N3005は再取得でHTTP 404。UTC \#189 minutesもcatalog上unpostedのため、未取得本文やWG勧告から会合採択を補っていない。

## 2026-11-02

- **Catalog**: `WG2 N4563` と誤表示されたコメントを PDF 表紙の `WG2 N4653` に基づいて補正。IRG N1022 / N1024–N1027 / N1129 / N1168 / N1210 / N1224 の番号再利用10資料は、文書番号を保ったまま本体 filename に基づく ID で区別し、全 URL を保持。PRI \#1–84 / \#86–176 の archive fragment を実在する anchor へ修正し、PRI \#174 の URL alias だけを取り込み元・関連リンクを保持して1行に統合した。
- **CI / review**: Quality の Action を Node.js 24 対応版へ更新し、Ubuntu 26.04 と cache prune を明示。IRG N1535 の未整理事項を編集ノートへ移した。
- **Tools / schema**: 任意位置の `<!-- editorial: … -->` を本文から分離する共通 API と、本文・編集用原文・位置と文脈付きノート一覧の表示を追加。graph / 参照集計からノートを除き、書き換え時の保持と構文を検証する。IRG N2439、WG2 N2092、IRG Meeting \#67 の編集作業記録を近接ノートへ移し、読者に必要な結果・予定・出典は本文に残した。

## 2026-10-25

- **Catalog**: UTC / WG2 / IRG / PRI の最新 register を同期し、過去 entries の削除なし。UTC に `L2/26-132R` / `145R3` / `260`〜`273` の16件を追加。`219` の文書割当、`226` の not used、`227` の日付、`231` / `233`〜`241` の公開・日付・URL等を更新。IRG に `N3001`〜`N3010` を追加（`3007`〜`3010` は未公開枠）。WG2 / PRI に目録差分なし。
- **Digest / identity**: UTC \#189のagenda・closed actions・PRI集約・7 WG reports、script packages、ISO CDAM 1 / MA consultation、5 UAX/UTR snapshots、5 emoji proposalsを精読してページ化。旧 `L2/26-219` / `226` の重複割当で記録していた Mongolian / Vithkuqi 文書を正しい [L2/26-207](documents/utc-l2-26-207.md) / [208](documents/utc-l2-26-208.md) へ移し、本文・relation・出典を修正。現行219は別のcommunity支援提案として更新した。
- **Wiki**: [UTC Meeting \#189](meetings/utc/utc-meeting-189.md) と [SEW script勧告event](events/sew-189-script-provisional-assignment-recommendations.md) を追加。MayaをVersion 1.6（481 + 32文字）、KORE SEBELIをVersion 13へ更新し、93 / 91 countの不一致を保持。関連topic・人物・入口を接続し、WG勧告とUTC採択、ISO相談回答と承認投票を区別した。
- **Fetch / review**: UTC更新対象28件と正規番号207 / 208を非Git cacheへ取得。Windows標準PDF rendererでMaya・KORE SEBELI・ESRの該当ページを画像照合。IRG N3001〜N3005は2026-10-25の取得でHTTP 404、N3006 experts listは取得。未取得文書の本文やIRG \#68の結果は要約しない。

## 2026-10-16

- **History continuation**: 1995～1996年の IRG N189 / N250 / N259 / N310 / N313 / N315 / N321 / N360 / N361 / N365 / N366 / N391 / N392 / N394R を精読し、14 Source Document pages、IRG 第4～7回と WG2 第31回の5 Meeting pages、6 canonical events を追加。[初期 IRG 議論](topics/early-irg-history.md)を1996年まで拡張し、三役兼任禁止の撤回、S-column 統合と2026年の SG-source 独立化、構成記法と Variation Mark、Extension A の repertoire / BMP 配置の段階を既存 topics へ接続。PDF 原文画像、正式決議と報告内引用の件数差、日付・注記・賛否を照合した。外部資料は非 Git cache に保持。

- **Catalog**: IRG 全12 register を過去分も refresh し、3032行を保持。追加9件は N085R、N094R、N179R、N180R、N181R、N186R、N194R、N486R、N679R。更新198件は N001–N003、N007–N008、N013、N055、N058、N080–N084、N086–N093、N095–N107、N110–N127、N129–N178、N182–N183、N187–N193、N196–N197、N200、N202、N208–N209、N213、N226、N255、N259、N310、N313、N315、N318、N321–N322、N325、N361、N364–N368、N382–N385、N388、N473、N479–N480、N485、N515、N536、N1018、N1036、N1130、N1163、N1204、N1221、N1309、N1458、N1464、N2083、N2113–N2114、N2116、N2127–N2128、N2233、N2422、N2614、N2644、N2749、N2935、N2946–N2949、N2968、N2990–N3000、N108R、N109R、N128R、N184R、N185R、N195R、N207R、N257R、N258R、N2107R2、N2115R、N2229R、N2230R、N2231R、N2232R、N2241R。更新 field は各文書の date / document_url / source / status / subject / related_links。現行 register から消えた既存番号・改訂版18件を保持し、過去 entries の削除なし。
- **History**: [初期 IRG 議論](topics/early-irg-history.md)を作成。1993-05-25 の設立案から第1～3回会合と1995年の components 討議を精読し、10 Source Document pages、3 Meeting pages、4 historical events を追加。source・統合・拡張方式・components・review 工程を現在の7 topics、IRG、Han family と相互接続した。
- **Current comparison**: 新たに公開された [IRG N2946](documents/irg-n2946.md)を digest し、[horizontal extension dispositions](events/irg-67-horizontal-extension-dispositions.md)と [WS2024 Version 6.0 schedule](events/irg-67-ws2024-version6-review-schedule.md)を追加。比較先の topic・proposal・meeting の後続確認と、N2968 の unused 変更を更新し、agenda を2026-10-15版へ再取得。IRG 勧告と Unicode / ISO data への反映完了は区別した。
- **Sources**: 初期資料15件・最新 recommendation と比較用の現行資料・agenda を非 Git cache へ取得。画像のみの設立提案、SC 2 設立決議、Users Guide、誤り報告、初期会合結論、components 討議は原文画像で照合。Users Guide の文字数表記差、Annex の当時の適用範囲、未公開資料の限界を明記した。

## 2026-10-14

- **Catalog**: 最新 UTC / WG2 / IRG / PRI を再取得し、過去目録を保持。UTC に `L2/26-140R` / `145R2` / `147R3` と `227`～`259` の36件、IRG に `N2929R2` / `N2961R3` / `N2969R` / `N2972R` の4件を追加。`IRG N2935` の日付、`N2988` / `N2989` の公開・表題・source・URL を更新。WG2 / PRI に差分なし。
- **Tools**: UTC の `NOTPOSTED` placeholder を unposted / URLなしとして扱う修正と回帰テスト。新規 `L2/26-231`～`242` の12件と既存 `146` の誤った available 状態を修正した。
- **Digest**: 新規 UTC 21件、IRG 5件の計26 Source Document pages を作成。既存 canonical [L2/26-140](documents/utc-l2-26-140.md)、[145](documents/utc-l2-26-145.md)、[147](documents/utc-l2-26-147.md) を改訂版へ更新し、別 registry / revision 番号は aliases に接続。Maya・Zou の repertoire / property table と Devanagari annotation の内部不一致を明示した。
- **Wiki / Event**: [IRG \#67](meetings/irg/irg-meeting-67.md) と [N2935](documents/irg-n2935.md) を会期中の進捗へ更新し、[TCA U+2403D source replacement](events/irg-67-tca-u2403d-source-replacement.md) を canonical event として追加。UK の条件付き回答、新規 Latin / Arabic / Indic / script 提案を topic / people へ接続した。
- **Fetch**: 更新対象31件を非 Git cache へ取得。`IRG N2946` / `N2978` / `N2979` / `N2980` / `N2981` / `N2982` は2026-10-14の再取得も HTTP 404。正式な recommendation / 次版 working set の本文は作らず、再確認先を保持した。

## 2026-10-13

- **Digest / Topic**: [kZVariant](topics/kzvariant.md) を追加し、[L2/15-266](documents/utc-l2-15-266.md)、[L2/19-015](documents/utc-l2-19-015.md)、[L2/19-186](documents/utc-l2-19-186.md) を精読・digest。既存 L2/19-281 / L2/19-328 に後続確認を追加し、L2/22-133 / L2/26-127、Unihan / security topics、John H. Jenkins、Han family と相互リンクした。UTC \#158 / \#159 / \#160 minutes で指示の対象を確認し、提案を採択済み一覧として扱わない。
- **Event**: [Unicode 13.0 kZVariant data overhaul](events/unicode-13-kzvariant-data-overhaul.md) を追加。正式 Unihan 12.0.0 / 13.0.0 を Git 管理外 cache に取得して比較し、行数・方向付き関係・組数と削除例を記録。UAX \#44 の公式記載「2,438 entries」と実データ集計の不一致を明示し、削除を spoofing field への自動移行と解釈しない。

## 2026-10-12

- **Catalog**: UTC / WG2 / IRG / PRI の最新 register を再取得。変更は IRG の9件で、`IRG N2935` / `N2943` の日付更新と `N2976` / `N2977` / `N2983`～`N2987` の公開・表題・source・URL を反映した。過去目録を保持し、UTC / WG2 / PRI に差分はなかった。
- **Digest**: [IRG N2943](documents/irg-n2943.md)、[N2976](documents/irg-n2976.md)、[N2977](documents/irg-n2977.md)、[N2983](documents/irg-n2983.md)、[N2984](documents/irg-n2984.md)、[N2985](documents/irg-n2985.md)、[N2986](documents/irg-n2986.md)、[N2987](documents/irg-n2987.md) を精読して8件の Source Document page を追加。glyph / property 変更表を画像でも照合し、PDF 内の日付と registry date を区別した。
- **Wiki**: [IRG N2935](documents/irg-n2935.md) と [IRG Meeting \#67](meetings/irg/irg-meeting-67.md) を開催初日の agenda へ更新。U+2EA07 の再検討、G / V-source 修正、China の feedback、UK の次期 Working Set 準備を関連 topic / document / member body と接続した。提案と修正意向を会合決定として扱わない。
- **Fetch**: 更新対象9件を非 Git cache に取得。`IRG N2946`、`N2978`、`N2979`、`N2980`、`N2981`、`N2982` は再取得でも HTTP 404。公開確認日を更新し、N2946 の空欄 registry date と会期末の区別を明記した。

## 2026-10-11

- **Resolved PRI follow-up**: PRI \#520 の canonical page [L2/26-108](documents/utc-l2-26-108.md) を再レビューし、[UAX \#60 Revision 3 確定](events/uax60-unicode-18-first-published-version.md)を追加。確定版と Unicode 18.0.0 の4 source data files を非 Git cache に取得し、Seal radical / source syntax と照合。関連 document / topic / meeting / Michel Suignard を接続し、current-topic links の表題を確定版へ整理。PRI \#546 は archive の登録完了と正式データへの接続を再確認し、IVD topic に解決済み review を反映した。

## 2026-10-10

- **PRI sync**: `--latest-only` でも Open Issues / Resolved Issues を毎回再取得し、同期時に新規・変更 entry と review 状態遷移を表示するよう修正。固定 archive の別 URL と過去目録を保持する回帰テスト、offline 再現と取得失敗時の目録保持テストを追加。catalog の `pri-520` / `pri-546` を `open` から `resolved` に更新し、PRI \#546 と UAX \#60 topic を再確認。変更された既存 PRI を `--refresh` で再取得・再レビューする手順を README / AGENTS に明記した。
- **IVD topic**: [Ideographic Variation Database](topics/ideographic-variation-database.md) を追加し、全10版の登録履歴、6 collections、UTS \#37 確定版、review と登録完了の確認経路を整理。PRI \#259 / \#354 / \#418 / \#456 / \#521 を取得・要約し、[CAAPH 登録完了](events/ivd-2025-07-14-caaph-registration.md)を追加。既存の PRI \#546、L2/26-112、登録完了を既に報告していた L2/26-215、JMJ / Unihan / Han family と入口を接続した。
- **IVD**: 取得済みの PRI \#546 が review 中の記述に留まっていたため、公開 archive を再取得し、公式 IVD 説明と 2026-08-03 / 2025-07-14 データを非 Git cache に取得・比較。[Moji_Joho 登録完了](events/ivd-2026-08-03-moji-joho-registration.md)を追加し、正式な 8 IVS 割当、9 件の非規範的な使用非推奨とデータ残存、collection URL 更新を反映。PRI / JMJ / Unihan / Japan / Ken Lunde と入口を接続した。

- **Catalog**: UTC / WG2 / IRG / PRI の最新 register を同期。UTC に `L2/26-181R` と `L2/26-219`～`L2/26-226`、IRG に `IRG N2939R` を追加し、`IRG N2935`、`N2941`、`N2978`～`N2984` の date / title / source / URL を更新した。過去目録を保持し、WG2 / PRI の目録差分はなかった。
- **Digest**: UTC の追加9件と [IRG N2939R](documents/irg-n2939r.md)、[IRG N2941](documents/irg-n2941.md) を精読して11件の Source Document page を追加。[IRG N2935](documents/irg-n2935.md) を2026-10-08版へ更新した。
- **Topics**: Script pipeline、Indic notation、properties / algorithms、code charts を新規提案に接続。IRG Meeting \#67、horizontal extensions、WS2024、working process、TCA と contributor pages に改訂 agenda / activity reports を反映した。提案・審議予定と会合決定を分離した。
- **Fetch**: 文書実体12件を非 Git cache に取得。`IRG N2946`、`N2978`、`N2979`、`N2980`、`N2981`、`N2982` の登録 URL は HTTP 404 だったため、本文の要約や会合結果を作らず、関連ページに公開状態と後続確認先を記録した。

## 2026-10-03

- **Catalog**: 最新の UTC / IRG register を同期し、L2/26-218 を追加。IRG N2831 の公開化、IRG N2929R、N2936、N2942、N2972、N2975 の公開と関連する registry dates / title を反映した。
- **Digest**: [L2/26-218](documents/utc-l2-26-218.md)、[IRG N2929R](documents/irg-n2929r.md)、[N2936](documents/irg-n2936.md)、[N2942](documents/irg-n2942.md)、[N2972](documents/irg-n2972.md)、[N2975](documents/irg-n2975.md) を追加。N2972 と N2975 の PDF が公開されたため、それぞれの提案・feedback を読んで要約した。
- **Topics**: IRG N2929 の改訂件数、Meeting \#67 の agenda と後続文書、T-source U+3097C feedback、Small Seal / UAX \#60 property proposal、China / SAT activity reports を関連ページへ反映した。

## 2026-09-25

- **Catalog**: Added `L2/26-217`; updated `IRG N2935`, `IRG N2938`, `IRG N2939`, `IRG N2940`, `IRG N2945`, and `IRG N2952` dates / title, and recorded newly linked `IRG N2972`, `IRG N2974`, and `IRG N2975`. The PDFs for `IRG N2972` and `IRG N2975` still returned HTTP 404.
- **Digest**: Added [L2/26-217](documents/utc-l2-26-217.md), [IRG N2933](documents/irg-n2933.md), [IRG N2952](documents/irg-n2952.md), [IRG N2974](documents/irg-n2974.md), and Meeting \#67 activity reports from [Macao SAR](documents/irg-n2938.md), [TCA](documents/irg-n2939.md), [Japan](documents/irg-n2940.md), and [Vietnam](documents/irg-n2945.md).
- **Topics**: Updated finite-automata review, radical assignment, T-source glyphs, horizontal extensions, WS2024, V-source evidence, Japan's IRG participation, and Meeting \#67 agenda with the new primary documents.

## 2026-09-23

- **Digest**: Added [IRG N2964](documents/irg-n2964.md) and [IRG N2965](documents/irg-n2965.md) for the Unicode 18.0 Han repertoire and block diagram, and [IRG N2966](documents/irg-n2966.md) for the SC 2/AG 1 membership call; linked them from the related topics.
- **Topics**: Connected the newly digested 2026 documents to IRG process, UNC, source/glyph, Unicode release, properties, emoji, charts, and script topics; added [IRG Working Process and Liaison](topics/irg-working-process-and-liaison.md) and [IRG Urgently Needed Ideographs](topics/irg-urgently-needed-ideographs.md).
- **Catalog**: Refreshed the 2026 IRG register: `IRG N2935` and `IRG N2950` dates changed, `IRG N2937` gained a date, and newly available `IRG N2973` replaced a reserved row.
- **Digest**: Added [L2/26-154](documents/utc-l2-26-154.md), [L2/26-212](documents/utc-l2-26-212.md), and [L2/26-214](documents/utc-l2-26-214.md) for UTC \#188 properties recommendations and later Word_Break proposals.
- **Digest**: Added [IRG N2969](documents/irg-n2969.md), [IRG N2970](documents/irg-n2970.md), [IRG N2962R2](documents/irg-n2962r2.md), [IRG N2963R3](documents/irg-n2963r3.md), and [IRG N2973](documents/irg-n2973.md) for Meeting \#67 input; updated the canonical [U-source horizontal extension](documents/utc-l2-26-147.md) to its 74-character R2 revision.
- **Digest**: Filled the remaining referenced 2026 document gaps: UTC \#188 [agenda](documents/utc-l2-26-150.md), [closed actions](documents/utc-l2-26-152.md), [PRI list](documents/utc-l2-26-153.md), [Editorial](documents/utc-l2-26-155.md), [ESR](documents/utc-l2-26-156r.md), [Charts](documents/utc-l2-26-159.md), and [SEI](documents/utc-l2-26-161.md) reports; [finite automata proposal](documents/utc-l2-26-135.md); IRG [feedback](documents/irg-n2889r2.md), [P&P draft](documents/irg-n2850r.md), [revised ToR](documents/irg-n2967.md), [MetaHan report](documents/irg-n2968.md), and [W3C report](documents/irg-n2971.md); and [PRI \#509](documents/pri-509.md).

## 2026-09-19

- **Topics**: Updated [Kana](topics/kana.md) and four source-document pages with the seven kana characters published in Unicode 18.0, including final code points, names, vertical decompositions, and `Vertical_Orientation` data; kept the topic timeline at proposal / review granularity and recorded release outcomes in the dedicated Unicode 18.0 section.

- **Topics**: Expanded [Unicode 18.0 Change Sources](topics/unicode-18-change-sources.md) and related release, properties / algorithms, script pipeline, Unihan, UAX \#60, Small Seal, and emoji topics with final 2026-09-16 repertoire, beta-to-final differences, versioned artifacts, and migration checks.

## 2026-09-18

- **Catalog**: Refreshed all current registry pages, adding UTC L2/26-150 through L2/26-216 plus revised entries, IRG N2961R2 through N2971 with reserved rows through N3000, and PRI \#555 through PRI \#560; WG2 had no manifest changes.
- **Tools**: Changed online registry sync to refresh root/latest pages by default while retaining historical-page caching, with regression tests and updated operation guidance.
- **Digest**: Rebuilt [UTC Meeting \#188](meetings/utc/utc-meeting-188.md) from [minutes L2/26-151](documents/utc-l2-26-151.md), [CJK & Unihan recommendations L2/26-157](documents/utc-l2-26-157.md), and [RMG report L2/26-160R](documents/utc-l2-26-160r.md); recorded the [Unicode 18.0 release authorization](events/utc-188-unicode-18-release-authorization.md), updated [IRG Meeting \#67](meetings/irg/irg-meeting-67.md), added [L2/26-215 / IRG N2944](documents/utc-l2-26-215.md), [L2/26-216](documents/utc-l2-26-216.md), and PRI \#555–\#560, and corrected the Maya digest to [L2/26-145R Version 1.2](documents/utc-l2-26-145.md).
- **Digest**: Initially refreshed [L2/26-145 / WG2 N5366](documents/utc-l2-26-145.md) and [L2/26-146 / WG2 N5367](documents/utc-l2-26-146.md), detailing the Codical format-control model, the incomplete Extended-A specification, and WG2 M73.14 review status without creating duplicate alias pages; the later L2/26-145R revision is recorded above.

## 2026-07-31

- **Digest**: Added [PRI \#534](documents/pri-534.md), separating the UAX \#38 Revision 40 draft from accumulated Unihan / UAX \#45 data feedback and tracking the UTC \#186/\#187 reviewed layers versus UTC \#188 follow-up.

## 2026-07-25

- **Digest**: Added [IRG N2914R](documents/irg-n2914r.md), separating Meeting \#67 venue, registration, visa, transportation, and accommodation logistics from the First Call, current agenda, and future recommendations.

## 2026-07-20

- **Digest**: Added [IRG N2934R](documents/irg-n2934r.md), documenting the Meeting \#67 First Call, Tokyo hybrid venue, registration and submission deadlines, and the later N2935 schedule change while keeping unpublished recommendations separate.
- **Digest**: Added [WG2 N5353](documents/wg2-n5353.md), connecting IRG Meetings \#65 / \#66 recommendations to WG2 actions while recording document migration, WS2024, disunification, source/glyph corrections, Singapore source, CJKV Components, CJK Hybrid Characters, and UTS \#37 status.

## 2026-07-17

- **Digest**: Added [WG2 N5360R](documents/wg2-n5360r.md), distinguishing the revised CD.4 draft dispositions from WG2 N5369 final decisions on Chisoi removal, Small Seal names, CJK Strokes sequences, and ballot progression.
- **Digest**: Added [L2/26-144](documents/utc-l2-26-144.md), documenting the proposed Medievalist / Tlahuica I with oblique stroke pair and historical Khakas I with descender pair while tracking UTC \#188 disposition separately.

## 2026-07-16

- **Digest**: Added [IRG N2767](documents/irg-n2767.md), separating the Meeting \#64 editorial dispositions on disunification, source and glyph updates, PnP, UNC, script-hybrid characters, and components from later plenary outcomes.
- **Digest**: Added [IRG N2786](documents/irg-n2786.md), connecting the original U+FACB / U+2F9FF disunification evidence and proposed source split to IRG N2834, IRG N2865, and M65.05.
- **Digest**: Added [IRG N2491R](documents/irg-n2491r.md), linking the Meeting \#45-\#56 source-remapping snapshot to IRG N2892 and the canonical IRG Disunified Ideographs history.

## 2026-07-15

- **Digest**: Added [IRG N2865](documents/irg-n2865.md), completing TCA's T6-6430 source-migration feedback chain from IRG N2834 through M65.05 and the U+2EA07 / U+2F9FF Character Delta pages.
- **Digest**: Added [IRG N2834](documents/irg-n2834.md), linking its six-edition Guangyun evidence and preferred U+2EA07 solution to M65.05 and the U+2EA07 / U+FACB / U+2F9FF Unicode 18.0 Character Delta pages.
- **Digest**: Added [IRG N2892](documents/irg-n2892.md), turning the Meeting \#45-\#65 disunification table into a dated source page and linking its source migrations to the canonical IRG Disunified Ideographs topic.
- **Digest**: Added [PRI \#544](documents/pri-544.md), summarizing the 17 CJK, script, properties, editorial, and chart reports routed to UTC \#188 while separating submitted feedback from later UTC dispositions.

## 2026-07-12

- **Topic**: Added [IRG Disunified Ideographs](topics/irg-disunified-ideographs.md) as the entry point for the official pending/implemented disunification tables and their UTC, WG2, and IRG decision trail.
- **Ingest**: Added the [Unicode 18.0 CJK glyph delta](delta/unicode-18.0/) index and 41 Character Delta pages covering every unified and compatibility ideograph listed by the draft delta charts, with Unicode 17.0/18.0 Unihan comparisons and IRG/UTC history.
- **Schema**: Added the Character Delta concept type for per-code-point Unicode version deltas instead of classifying these pages as Synthesis.

## 2026-07-11

- **Navigation**: Improved the generated event index with linked topic titles, a body-based view, and a `--check` mode for reproducible navigation updates.
- **Navigation**: Replaced the root's duplicate 49-topic listing with a curated current-focus entry point, recent canonical milestones, family navigation, and links to the complete topic and document indexes; updated review checks to require a compact curated root plus the complete Topics index.
- **Navigation**: Reorganized the Source Document index by registry and descending year, with a repeatable generator that preserves existing digest descriptions.
- **Review**: Clarified future-meeting state: IRG N2946 is a reserved Meeting \#67 register row whose PDF still returns HTTP 404, and UTC \#188 post-\#187 documents are tracking candidates rather than confirmed agenda items.
- **Maintenance**: Made concept alias collisions a validation error and separated broad specification names, concrete L2 revisions, and PRI review-record identities for UTR \#25, UTR \#59, and UTS \#61.

## 2026-07-10

- **Digest**: Added [IRG N2442](documents/irg-n2442.md), [IRG N2656](documents/irg-n2656.md), and [IRG N2874R](documents/irg-n2874r.md), connecting GBK corrections and source-reference uniqueness rules with the later G-source bulk update and glyph-feedback chain.
- **Maintenance**: Linked 102 resolvable document references in 24 topic history tables and added a repeatable timeline-linking tool; unresolved document numbers remain plain code until a Source Document page exists.
- **Synthesis**: Expanded [CJKV Components](topics/cjkv-components.md) with a variant-handling decision summary, separating ordinary UCV-range variation, representative glyph changes, component use cases, and NUCV / source-separation grounds for disunification.
- **Digest**: Added [IRG N2887](documents/irg-n2887.md), [IRG N2888](documents/irg-n2888.md), and [IRG N2899](documents/irg-n2899.md), connecting the WS2024 Version 4.0 snapshot and consolidated comments to the IRG Meeting \#66 agenda and outcomes.
- **Digest**: Added [IRG N2689](documents/irg-n2689.md), [IRG N2840](documents/irg-n2840.md), and [IRG N2863](documents/irg-n2863.md), covering the remaining bulk-reference, glyph, and G3/G5 inputs consolidated by IRG N2864R.
- **Digest**: Added [WG2 N4755](documents/wg2-n4755.md), [WG2 N4853](documents/wg2-n4853.md), and [WG2 N4973](documents/wg2-n4973.md), filling the Small Seal feedback and ad hoc consensus path from N4716 to N5089.
- **Digest**: Added [IRG N1531](documents/irg-n1531.md), [IRG N2835R](documents/irg-n2835r.md), and [IRG N2838](documents/irg-n2838.md), completing the Extension D withdrawal/evidence pair and the GCH/GCY bulk-reference proposal/feedback pair.
- **Digest**: Added [IRG N743](documents/irg-n743.md), [IRG N1528](documents/irg-n1528.md), and [IRG N1532R](documents/irg-n1532r.md), linking Extension C / D submission evidence to the modern G-source reference review chain.
- **Digest**: Added [IRG N2837](documents/irg-n2837.md), [IRG N2868](documents/irg-n2868.md), and [IRG N2864R](documents/irg-n2864r.md), tracing the GXC edition dispute and the 1,538-character G-source reference update into the later IRG N2923R review chain.
- **Digest**: Added [WG2 N4716](documents/wg2-n4716.md), [WG2 N5089](documents/wg2-n5089.md), and [IRG N2910](documents/irg-n2910.md), connecting the early Small Seal source-variation model and informal review history with the IRG \#66 WS2024 editorial conclusions.
- **Digest**: Added [L2/21-134](documents/utc-l2-21-134.md), [L2/24-273](documents/utc-l2-24-273.md), and [L2/25-220](documents/utc-l2-25-220.md), covering IDS component collection data, the Initial Teaching Alphabet proposal, and the UTC \#185 public-feedback intake.
- **Digest**: Added [PRI \#533](documents/pri-533.md) and [L2/25-267](documents/utc-l2-25-267.md) for UTR \#25 Unicode Support for Mathematics Revision 16 and opened [Mathematical Text Support](topics/mathematical-text-support.md), separating broad math text / `Math` property / `MathClass` data guidance from the Leibnizian and historic mathematical symbols proposal chain.

## 2026-07-09

- **Digest**: Added [PRI \#545](documents/pri-545.md), [PRI \#549](documents/pri-549.md), [PRI \#550](documents/pri-550.md), [PRI \#551](documents/pri-551.md), and [PRI \#554](documents/pri-554.md) for Unicode 18.0 UAX \#11 / \#42 / \#41 / \#14 / \#24 public reviews, connecting East_Asian_Width, UCD XML, common references, line breaking, and Script property updates to the Unicode 18.0 beta review bundle.
- **Digest**: Added [PRI \#552](documents/pri-552.md) for UAX \#29 Unicode Text Segmentation Revision 48, connecting GB9c / `Indic_Conjunct_Break` changes to Unicode 18.0 beta review, UAX \#44 derived data, Indic text behavior, and UTC \#188 tracking.
- **Digest**: Added [PRI \#553](documents/pri-553.md) for UTS \#39 Unicode Security Mechanisms Revision 33, connecting Unicode 18.0 security / confusables review to the beta package, PAG report, CJK Security Confusables, and UTC \#188 tracking.
- **Digest**: Added [PRI \#547](documents/pri-547.md) for UAX \#44 Revision 37, connecting Unicode 18.0 UCD directory structure, UAX \#60 data-file documentation, and beta release data review to properties / release topics.
- **Digest**: Added [PRI \#548](documents/pri-548.md) for the Unicode 18.0.0 Beta public review close, connecting the RMG schedule, beta review package, and UTC \#188 content-finalization tracking.
- **Digest**: Added [PRI \#546](documents/pri-546.md) for the open Moji_Joho IVD additional-sequences review, connecting WG2 N5221 / JMJ horizontal extension follow-up to UTS \#37, Unihan data format, and Japan activity pages.
- **Tooling**: Added Unicode Public Review Issues (PRI) as a catalog source, including current open issues and resolved issue pages 1-554, with `PRI #...` document-number parsing, fetch support, digest-candidate mention handling, and parser tests.
- **Digest**: Added [WG2 N5211](documents/wg2-n5211.md) and [Suzuki Toshiya](people/suzuki-toshiya.md), connecting the 14-column Small Seal source comparison chart and source caveats into the N5209 / N5230 / N5273 / N5294R3 discussion path.
- **Digest**: Added [WG2 N5230](documents/wg2-n5230.md), connecting TCA's N5209 feedback on THX-uncollected Small Seal entries and 2,883 modern CJK correspondence corrections to the later N5273 / N5294R3 repertoire path.
- **Digest**: Added [WG2 N5273](documents/wg2-n5273.md), connecting the N5209 55-entry review to the later N5294R3 Small Seal repertoire and N5306 review convergence.
- **Digest**: Added [WG2 N5294R3](documents/wg2-n5294r3.md), [WG2 N5312](documents/wg2-n5312.md), [WG2 N5313R](documents/wg2-n5313r.md), [WG2 N5327](documents/wg2-n5327.md), [WG2 N5337](documents/wg2-n5337.md), and [WG2 N5346](documents/wg2-n5346.md), connecting the Small Seal feedback chain from N5294 / N5306 review through N5341 code chart corrections and N5344R2.
- **Digest**: Added [L2/10-198](documents/utc-l2-10-198.md) for UTR \#45 Revision 3, connecting status-field changes, DYC caveats, and the UTC source / IRG evidence distinction to the UAX \#45 topic.
- **Digest**: Added [IRG N1081](documents/irg-n1081.md) and [IRG N1133](documents/irg-n1133.md) as 2004-2005 CJKV Components precursors, connecting China component encoding data and TCA/CNS 11643 decomposition rules to the later CJKV Components topic.
- **Digest**: Added [IRG N2367](documents/irg-n2367.md) for Japan Activity Report (May 2019), connecting Japan NB's IRG Working Set review resource constraint to the later [IRG N2721](documents/irg-n2721.md) active participation request and JMJ horizontal extension review path.
- **Digest**: Added [IRG N2895](documents/irg-n2895.md) for CJKV Components feedback on source coverage, use-case criteria, disunification comments, and the component / CJK ideograph boundary, linking it to [IRG N2878R3](documents/irg-n2878r3.md).
- **Digest**: Added [IRG N2702](documents/irg-n2702.md) and [IRG N2765](documents/irg-n2765.md) for IRG Meeting \#63/\#64 recommendations, connecting early CJKV Components decisions, CMEX review tooling, UCV / NUCV updates, and WS2024 schedule history.
- **Digest**: Added [WG2 N5253](documents/wg2-n5253.md) for ISO/IEC 10646 7th edition stabilization considerations, linking Unicode data / annex normative references to the later code chart externalization path in [WG2 N5315](documents/wg2-n5315.md), [WG2 N5363R](documents/wg2-n5363r.md), and the ISO/IEC 10646 topic.
- **Tooling**: Recorded document fetch failures in a local ignored fetch-failure index and made `find_digest_candidates.py` / `wiki_stats.py` exclude latest failed fetches by default, so currently 404 IRG follow-up documents no longer dominate next-work rankings.
- **Refine**: Canonicalized [WG2 N5348R](documents/wg2-n5348r.md) from the non-catalog `wg2-n5348` page id to catalog entry `wg2-n5348r`, preserving `WG2 N5348` as an alias and updating Small Seal, Michel Suignard, N5355, and CD.4 disposition links.
- **Digest**: Added [L2/22-073](documents/utc-l2-22-073.md), [L2/23-203](documents/utc-l2-23-203.md), and [L2/26-028R](documents/utc-l2-26-028r.md), opened [N'ti Script](topics/nti-script.md), and connected the African scripts status reports through the January / April 2026 N'ti proposal revisions to SEW, `Joining_Type`, KORE SEBELI, and the script proposal family.
- **Digest**: Added [L2/20-180](documents/utc-l2-20-180.md), [L2/21-209](documents/utc-l2-21-209.md), [L2/22-222](documents/utc-l2-22-222.md), [L2/24-246](documents/utc-l2-24-246.md), and [L2/26-050R](documents/utc-l2-26-050r.md), opened [KORE SEBELI Script](topics/kore-sebeli-script.md), and connected the 106 -> 95 -> 93 / 91 repertoire changes to [L2/26-132](documents/utc-l2-26-132.md), UTC \#188 tracking, and the script proposal family.
- **Digest**: Added [L2/24-012](documents/utc-l2-24-012.md), [L2/24-067](documents/utc-l2-24-067.md), and [L2/24-165](documents/utc-l2-24-165.md) for UTC \#178-\#180 CJK & Unihan recommendations, linking the 2024 `kMandarin` action chain, UAX \#45 FutureWS intake, and U-source horizontal extension precedents to later [L2/26-084](documents/utc-l2-26-084.md) / [L2/26-099](documents/utc-l2-26-099.md) coverage.
- **Digest**: Added [L2/13-116](documents/utc-l2-13-116.md) and opened [Leke Script](topics/leke-script.md), connecting the 2013 revised proposal to [L2/26-129](documents/utc-l2-26-129.md), WG2 \#73 Amendment 1 starting repertoire documents, and the script proposal family.
- **Digest**: Added [WG2 N5310R](documents/wg2-n5310r.md) and [WG2 N5340](documents/wg2-n5340.md), opened [Dai Xaau Script](topics/dai-xaau-script.md), and connected the Tai Xaau / Dai Xaau proposal chain from WG2 \#72 M72.15 through [WG2 N5368](documents/wg2-n5368.md) to the script proposal family.
- **Digest**: Added [L2/19-281](documents/utc-l2-19-281.md) for the `kZVariant` 93-pair data proposal, resolving the missing counterpart to `L2/19-282` and linking it into [CJK Security Confusables](topics/cjk-security-confusables.md), [Unihan Database Maintenance](topics/unihan-database-maintenance.md), and the later `L2/19-328` / `L2/22-133` / `L2/26-127` chain.
- **Digest**: Added Source Document pages for `L2/26-043`, `057`, `064`, `071`, `072`, `080`, `083`, and `085`, expanded [UTC \#187 UAX \#45 FutureWS additions](events/utc-187-uax45-futurews-additions.md), and opened [CJK Abbreviated and Simplified Ideographs](topics/cjk-abbreviated-and-simplified-ideographs.md) for the abbreviated / simplified-form subset of the 2026 UAX \#45 additions.
- **Digest**: Added [IRG N2860](documents/irg-n2860.md) and [IRG N2861](documents/irg-n2861.md), opened [T-source Representative Glyph Issues](topics/t-source-representative-glyph-issues.md), and linked the N2860 -> N2861 -> N2927R chain to TCA, Ma Shijie, IRG Meeting \#66, UTC \#187, and Unicode 18.0 source-data tracking.
- **Digest**: Added [IRG N891](documents/irg-n891.md) and [IRG N1519](documents/irg-n1519.md) for the China Extension C1 / CJK_D G-source evidence history, linking them to U+2CCA3 / `GZFY-00932`, G-source representative glyph issues, China, and the `IRG N2955` Ext D wording correction.
- **Digest**: Added predecessor FS / SC guideline pages for [IRG N1105](documents/irg-n1105.md), [IRG N2171](documents/irg-n2171.md), and [IRG N2221](documents/irg-n2221.md), connecting N954AR amendments and stroke counting guideline consolidation to N2862R2, N2951, and [IRG Indexing Rules](topics/irg-indexing-rules.md).
- **Digest**: Added [IRG N2862R2](documents/irg-n2862r2.md) and [IRG N2915](documents/irg-n2915.md) for the SC / FS guideline feedback chain, created [Kim Kyongsok](people/kim-kyongsok.md), and linked the accepted N2862R2 -> N2951 path from IRG indexing rules, Meeting \#66 recommendations, and Eiso Chan.
- **Digest**: Added [WG2 N4688](documents/wg2-n4688.md) for the 2015 Small Seal complete proposal, linking its 11,108-character Tenghuaxie appendix, `L2/15-281` alias, and N5105 reduction to the Small Seal topic, N4634, N5105, N5344R2, TCA, and China pages.
- **Digest**: Added Source Document pages for [WG2 N4634](documents/wg2-n4634.md), [WG2 N5105](documents/wg2-n5105.md), [WG2 N5108](documents/wg2-n5108.md), and [WG2 N5209](documents/wg2-n5209.md), connecting the initial Small Seal proposal, revised appendix, WG2 \#68 discussion report, and source-mapping/database considerations to Small Seal, UAX \#60, N5344R2, TCA, China, and Michel Suignard pages.
- **Refine**: Canonicalized the Small Seal revised proposal page from `wg2-n5344` to catalog entry `wg2-n5344r2`, expanded its digest from the fetched `WG2 N5344R2` PDF, and updated Small Seal, UAX \#60, WG2 meeting, event, and people links to the canonical document concept.
- **Digest**: Added [WG2 N5307R](documents/wg2-n5307r.md) for Small Seal glyph mapping principles, connecting THX / CCZ / QJZ / DYC unification and disunification criteria to the revised Small Seal proposal and code chart data.
- **Digest**: Added Source Document pages for `L2/26-095`, `L2/26-106`, `L2/26-107`, `L2/26-108`, and `L2/26-109`, opening topics for [Arabic Mark Rendering](topics/arabic-mark-rendering.md) and [Egyptian Hieroglyph Data and Unikemet](topics/egyptian-hieroglyph-data-and-unikemet.md), and linking UAX \#53 / \#57 / \#60 / UTS \#10 proposed updates into Unicode 18.0, UTC \#187, properties, release, and text-model entry points.
- **Digest**: Added Source Document pages for `L2/26-015R`, `L2/26-087`, `L2/26-088`, `L2/26-090`, and `L2/26-091`, connecting N'ko Bambara, N'ti, Khmer Candrabindu, Hebrew elongated geresh, and Mongolian standardized variants proposals to script pipeline and properties topics.
- **Digest**: Added Source Document pages for `L2/26-113` and `L2/26-114`, linking Kodava Kannada diacritics and Sunuwar / Wambule Devanagari vowel length mark proposals to Indic notation/rendering, script pipeline, and UTC \#188 tracking; added WG2 aliases for corresponding Leibnizian / historic mathematical symbol proposals already digested under UTC document numbers.

## 2026-07-08

- **Refine**: Added [Script and Notation Proposals](families/script-and-notation-proposals.md) and [Text Model and Core Specification](families/text-model-and-core-specification.md) as Synthesis pages, grouping the remaining non-Han / non-emoji script, notation, text-model, and ISO publication topics that were unassigned in `tools/wiki_stats.py`.
- **Tooling**: Added `tools/wiki_stats.py` to summarize concept counts, Source Document coverage by registry / document type, digest candidates, recent unpaged available catalog entries, unresolved relations, and Synthesis membership gaps for deciding next wiki work.
- **Digest**: Added Source Document pages for `IRG N2911`, `IRG N2916`, `IRG N2918`, `IRG N2919R`, `IRG N2923R`, `IRG N2927R`, `IRG N2930`, `L2/26-074`, and `L2/26-084`, connecting IRG Meeting \#66 source-data decisions and UTC \#187 Unihan property / `kMandarin` updates to existing IRG source-data, G-source, V-source, horizontal extension, Unihan, and Unicode 18.0 topics; updated fetch / PDF extraction tools to report 404s and unusable text extraction without traceback.
- **Digest**: Added the [Emoji](families/emoji.md) family and [Emoji Repertoire Proposals](topics/emoji-repertoire-proposals.md), digesting `L2/25-230R`, `L2/25-252` through `L2/25-259`, `L2/26-008R`, and `L2/26-048` to connect Unicode 18.0 emoji candidates, CRACKING FACE replacement, UTS \#51, CLDR keyword intake, and ESR interoperability review.
- **Digest**: Added Source Document pages for `L2/24-109`, `L2/26-040R2`, `L2/26-089`, `L2/26-117`, `L2/26-118`, `L2/26-119`, and `L2/26-120`, opened [Shaaldaa Script](topics/shaaldaa-script.md), and linked SEW / WG2 Amendment 1 follow-up for Shaaldaa, Belarusian Ruble sign, Latin phonetic additions, and U+06C4 glyph correction.
- **Digest**: Added Source Document pages for `L2/25-131`, `L2/26-062`, `L2/26-065`, `L2/26-070R`, `L2/26-079`, `L2/26-104`, and `L2/26-110`, linking SEW, PAG, ESR, Indic rendering, and Leibnizian / historic symbols topics; `IRG N2952`, `IRG N2933`, and `L2/26-109` remain blocked by unavailable or unusable source extraction.
- **Digest**: Added Source Document pages for `L2/25-100`, `L2/26-068`, and `L2/26-111`, and opened [East Asian Spacing](topics/east-asian-spacing.md) and [Unicode Set Notation](topics/unicode-set-notation.md) as newly extracted topic candidates from unresolved recent document references.
- **Refine**: Split [V-source Representative Glyph Issues](topics/v-source-representative-glyph-issues.md) from the broader IRG source-data topic, linking U+268A1 / U+268A2 evidence review and U+2B8A0 UTC data updates from related documents, meetings, people, and the Han family.
- **Digest**: Added `IRG N2928` and `IRG N2953` Source Document pages for the U+268A1 / U+268A2 V-source glyph issue, and linked the follow-up chain from IRG Meeting \#66/\#67, source-data, Ng Koon Hang, and Vietnam pages.
- **Digest**: Continued recent IRG digest work by adding [IRG N2960](documents/irg-n2960.md) for UK-source horizontal extensions and linking it from IRG Meeting \#67, CJK Horizontal Extensions, and UK.
- **Digest**: Expanded WG2 Meeting \#72 and \#73 coverage, adding Source Document pages for the agendas, code chart / disposition / amendment documents, SEI liaison and Dai Xaau materials, and opening [ISO/IEC 10646 Edition and Code Charts](topics/iso-10646-edition-and-code-charts.md).
- **Digest**: Prepared UTC \#188 candidate coverage from post-\#187 documents, adding Source Document pages for `L2/26-128` through `L2/26-149` candidates and opening topics for East Asian quotation marks, Chinese folk music notation, Indic script notation/rendering, Leibnizian historic math symbols, Maya hieroglyph encoding, and plain-text composition / overstriking.
- **Digest**: Digested the latest public UTC \#187 working group reports, adding Source Document pages for `L2/26-092`, `096`, `097`, `098`, `100`, `101`, and `126`, and created topic entries for release coordination, properties / algorithms, script pipeline, and emoji interoperability.
- **Refine**: Unified [Kana](topics/kana.md) chronology document cells on Source Document links, added `L2/99-238` and `WG2 N2092` digests, and documented / checked the derived document catalog overlay used for exceptional non-registry entries.
- **Ingest**: Implemented topic split issue \#10 by adding [CJK Multi-Syllabic and Abbreviation Characters](topics/cjk-multi-syllabic-and-abbreviation-characters.md), digesting `IRG N2792`, `IRG N2828`, `IRG N2867R`, and `IRG N2885R`, and keeping [CJK Hybrid Characters](topics/cjk-hybrid-characters.md) focused on script-hybrid block policy.
- **Ingest**: Implemented topic split issue \#9 by adding [JMJ Horizontal Extension Review Path](topics/jmj-horizontal-extension-review-path.md), digesting `WG2 N5221`, `IRG N2721` / `WG2 N5284`, `IRG N2722`, and `WG2 N5301`, and narrowing [J-source and JMJ Source Issues](topics/j-source.md) to post-extension correction / disposition.
- **Ingest**: Added Taiwanese Kana coverage to [Kana](topics/kana.md), digesting `L2/20-233`, `L2/20-280`, and `L2/20-209R` and linking Kana Extended-B / Minnan tone mark status to the Unicode code chart.
- **Refine**: Moved `L2/25-213` and the broader Unihan `kJapanese` reading discussion out of [Kana](topics/kana.md) and kept it under [Unihan Database Maintenance](topics/unihan-database-maintenance.md).
- **Refine**: Normalized the chronology table in [Kana](topics/kana.md) so document cells use links and event descriptions are led by the document submitter.
- **Ingest**: Implemented topic split issue \#8 by adding [Unihan Data Format and Property Syntax](topics/unihan-data-format-and-property-syntax.md), digesting `L2/26-112`, `L2/26-134`, and `L2/26-148`, and linking UAX \#38 / UTS \#37 / RSIndex.txt / `kTotalStrokes` data-format updates from Unihan, Unicode 18.0, IRG indexing, and UTC pages.
- **Ingest**: Implemented topic split issue \#7 by adding [UCV and NUCV Lists](topics/ucv-nucv-lists.md), digesting `IRG N2931`, and linking the unification-policy angle from IRG indexing, CJKV Components, Unihan maintenance, and Meeting \#67 pages.
- **Tooling**: Tightened frontmatter parsing to reject unquoted `#` in values, fixed affected metadata including `L2/26-105`, and added regression tests for scalar and inline-list aliases.
- **Ingest**: Opened tracking issues for topic split candidates and implemented issue \#6 by splitting [G-source Glyph and Source Reference Issues](topics/g-source-glyph-and-reference-issues.md) from the broader IRG source data topic, adding source document pages for `IRG N2954` through `IRG N2962`.
- **Digest**: Added IRG source document pages for J-source disposition, `kIRG_SGSource`, G-source horizontal extension, WS2024 v5, radical assignment rules, and FS / SC guidelines; noted registry 404s for `IRG N2933` and `IRG N2952`.
- **Tooling**: Added `tools/find_digest_candidates.py` to rank available catalog documents referenced from wiki frontmatter or body text but missing Source Document pages, with topic filters, topic exclusion, source-type filters, and JSON output.
- **Digest**: Continued Kana source coverage with early Hentaigana, Small Kana, YE / HENTAIGANA「江」, and ARCHAIC WU documents, and updated wiki relation resolution to follow document-number aliases.
- **Review**: Investigated proposal pages with weak downstream discussion links, adding `L2/26-093` minutes as a decision source, recording confirmed U-source outcomes for `L2/07-159`, `L2/11-439`, and `IRG N2439`, and marking 2025 Japanese ideograph proposals as pending where current catalog/cache show no UTC decision.
- **Tooling**: Added a wiki review check for source-document body mentions of cataloged documents that are not captured in frontmatter or links, and added Source Document pages for `L2/22-279`, `L2/26-105`, `WG2 N5296`, and `WG2 N5306` to clear high-frequency unresolved document references.
- **Digest**: Added source document pages for Kana-related documents from `L2/07-421` through `L2/23-127`, covering YE, Hentaigana, small kana, missing kana, Unihan `kJapanese`, Kana ligatures, Ryukyuan superscript Katakana, and alternate Katakana NE / WI.
- **Ingest**: Integrated broader U-source coverage into [UAX \#45 / U-Source Ideographs](topics/uax45-u-source-ideographs.md), added document digests from `L2/07-159` through `L2/26-147`, and added [John H. Jenkins](people/john-h-jenkins.md) as a recurring UAX \#45 / Unihan contributor.
- **Review**: Added source document pages for `IRG N2909`, `IRG N2935`, `WG2 N5304`, and `WG2 N5354`, and replaced stale unconfirmed/tentative references for catalog-available IRG follow-up documents.

## 2026-07-07

- **Refine**: Added `document_type` frontmatter for source documents, moved proposal pages from `## 決定・Action Item` to `## 提案内容`, and added [UTC \#187 UAX \#45 FutureWS additions](events/utc-187-uax45-futurews-additions.md) as the canonical event for the UAX \#45 FutureWS decision.
- **Ingest**: Digested recent UTC documents related to Japan, adding [Japanese Place-Name Ideographs](topics/japanese-place-name-ideographs.md), [Japanese Historical Ideographs](topics/japanese-historical-ideographs.md), and source document pages for `L2/25-053`, `L2/25-221`, `L2/25-274`, and `L2/26-044`.
- **Extract**: Found concepts mentioned in body text but missing from both frontmatter relations and Markdown links, adding [CJK Strokes Variation Sequences](topics/cjk-strokes-variation-sequences.md), [UAX \#60 Data for Large East Asian Scripts](topics/uax60-large-east-asian-scripts.md), and [L2/26-073R](documents/utc-l2-26-073r.md), then linked them back from `L2/26-099`, `L2/26-102`, and [Unicode 18.0 Change Sources](topics/unicode-18-change-sources.md).
- **Ingest**: Added [CJK Hybrid Characters](topics/cjk-hybrid-characters.md) and [IRG M65.24 CJK Hybrid Characters](events/irg-m65-24-cjk-hybrid-characters.md), summarising how IRG treats Han-like characters that include Kana, Bopomofo, Latin, Hangul, or other non-Han components, with source pages for `IRG N2826`, `IRG N2866R2`, and `IRG N2893`.
- **Ingest**: Added [Kana](topics/kana.md) covering YE, hentaigana, small kana, kana ligatures, alternate Katakana NE / WI, and Unihan `kJapanese` readings, with source document pages for recent UTC kana proposals from `L2/24-150` through `L2/25-213`.
- **Ingest**: Expanded [WG2 M73.01 Small Seal CD4 disposition](events/wg2-m73-01-small-seal-cd4-disposition.md) with `WG2 N5369` details, added [WG2 N5355](documents/wg2-n5355.md) and [WG2 N5369](documents/wg2-n5369.md), and clarified `zhèngzì`（正字）, `zhèngzhuàn`（正篆）, `chóngwén`（重文）, and `liding`（隷定）notations.
- **Ingest**: Expanded [CJK Security Confusables](topics/cjk-security-confusables.md) with earlier `IRG N2206`, `L2/19-282`, `L2/19-328`, `L2/22-133`, and `L2/25-031` context, connecting UTS \#39 confusables to Unihan `kSpoofingVariant` / `kZVariant`, Han identifier policy, and easily confused ideograph annotations.
- **Ingest**: Tracked [CJK Security Confusables](topics/cjk-security-confusables.md) through `L2/26-082`, `L2/26-086`, `L2/26-099`, and `L2/26-127`, adding source document pages for the first review request, broader mid-priority confusables listing, and second review request.
- **Summarise**: Added [UTC Meeting \#187](meetings/utc/utc-meeting-187.md) and [UTC Meeting \#188](meetings/utc/utc-meeting-188.md), separating published \#187 agenda/minutes and working group reports from the \#188 Unicode 18.0 content-finalization tracking page.
- **Ingest**: Added [Unicode 18.0 Change Sources](topics/unicode-18-change-sources.md) and [L2/26-102](documents/utc-l2-26-102.md), covering the official Unicode 18.0 draft / beta pages, RMG timeline, UCD / UAX / UTS change sources, and ISO/IEC 10646 7th edition synchronization points.
- **Refine**: Split the time-based Recent UTC CJK and Unihan Documents page into durable concept topics: [Unihan Database Maintenance](topics/unihan-database-maintenance.md), [UAX \#45 U-Source Ideographs](topics/uax45-u-source-ideographs.md), [CJK Security Confusables](topics/cjk-security-confusables.md), and [Ideographic Punctuation Proposals](topics/ideographic-punctuation-proposals.md).
- **Ingest**: Added [L2/26-099](documents/utc-l2-26-099.md) as a source document page for CJK & Unihan Working Group Recommendations for UTC \#187, and linked its PRI, UAX \#45, IRG \#66, and WG2 \#73 follow-up documents from related topic and meeting pages.
- **Ingest**: Added initial UTC CJK / Unihan coverage for `L2/26-099`, `L2/26-105`, `L2/26-112`, `L2/26-127`, `L2/26-133`, `L2/26-134`, `L2/26-136`, `L2/26-147`, and `L2/26-148`, and added [Ken Lunde](people/ken-lunde.md) as a recurring UTC / CJK & Unihan document source.

## 2026-07-06

- **Migration**: Extracted Small Seal, CJKV Components, and `kIRG_SGSource` milestones into Event pages and linked related topic, meeting, and people pages to those canonical summaries.
- **Migration**: Added Event pages for J-source milestones and shortened duplicate summaries in [J-source and JMJ Source Issues](topics/j-source.md), [Japan](people/japan.md), and [WG2 Meeting \#72](meetings/wg2/wg2-meeting-72.md) to event links.
- **Ingest**: Added [J-source and JMJ Source Issues](topics/j-source.md), covering `WG2 N5221`, `IRG N2722`, `WG2 N5296`, WG2 \#72 `M72.07`, `IRG N2859`, and `IRG N2870`.
- **Refine**: Expanded [Japan](people/japan.md) with WG2-specific activity from `WG2 N5221`, `WG2 N5296`, `WG2 N5301`, `WG2 N5304`, and `WG2 N5311`, and updated [WG2 Meeting \#72](meetings/wg2/wg2-meeting-72.md) with J-source glyph correction and Niigata host details.
- **Ingest**: Added [Japan](people/japan.md) as a member body page from `IRG N2721` / `WG2 N5284`, `IRG N2859`, `IRG N2870`, and `IRG N2934R`, summarising recent Japan NB / J-source activity.
- **Catalog**: Added derived document entries for `IRG N2878`, `IRG N2878R`, and `IRG N2878R2` with `status: referenced` and provenance, so revision lineage outside IRG register rows remains visible in the catalog.
- **Refine**: Updated the [CJKV Components](topics/cjkv-components.md) chronology to cite the new `irg-n2878`, `irg-n2878r`, and `irg-n2878r2` catalog entries and their provenance directly.
- **Refine**: Fetched `IRG N2878R`, recorded its document-header date `2025-10-12` in the derived catalog entry, and replaced relative chronology labels such as `2025-10-10以前` and `2025-12-19期限` in [CJKV Components](topics/cjkv-components.md).
- **Refine**: Revised the CJKV Components chronology so `IRG N2878` is dated as `2025-10-10以前` from surrounding evidence instead of a year-only entry, and clarified the `N2878R` / `R2` / `R3` sequence.
- **Catalog**: Updated registry extraction so primary document URLs can supply revision suffixes and same-number linked `original` / `draft` / `revision` documents are emitted as separate catalog entries. Regenerated UTC and WG2 manifests from the offline registry cache.
- **Clarify**: Added the role of `IRG N2878` / `IRG N2878R` to [CJKV Components](topics/cjkv-components.md), noting that they are intermediate revisions cited by `IRG N2878R3` and feedback documents rather than standalone catalog entries.
- **Track**: Expanded [CJKV Components](topics/cjkv-components.md) into a discussion-tracking page covering IRG \#63 through \#67, IRG N2733R, N2799, N2852, N2878R3, N2890, N2917, WG2 N5358, and the Unicode 19.0 target status. Added source document summaries for the main proposal and feedback documents.
- **Migration**: Converted the wiki to an OKF v0.1 bundle structure by adding [index](index.md), replacing README stubs with directory indexes, and adding OKF concept metadata.
- **Summarise**: Created an [IRG Meeting \#66](meetings/irg/irg-meeting-66.md) summary from IRG N2899, N2909, N2910, and N2911, linking the recommendations to WS2024, horizontal extension, source data, kIRG_SGSource, CJKV Components, and indexing rule topics.
- **Ingest**: Created initial [People](people/) pages for core standards bodies, IRG member bodies / sources, and recurring contributors connected to Small Seal Script and IRG Meeting \#67 agenda topics.
- **Ingest**: Created [IRG Meeting \#67](meetings/irg/irg-meeting-67.md) agenda page and topic pages for [IRG Working Set 2024](topics/irg-working-set-2024.md), [CJK Horizontal Extensions](topics/cjk-horizontal-extensions.md), [IRG source data and representative glyphs](topics/irg-source-data-and-representative-glyphs.md), [kIRG_SGSource](topics/kirg-sgsource.md), [CJKV Components](topics/cjkv-components.md), and [IRG indexing rules](topics/irg-indexing-rules.md) from IRG N2935 plus related IRG documents N2878R3, N2909, N2925, N2926, N2929, N2931, N2932, N2951, and N2953-N2962.
- **Ingest**: Created the initial [Small Seal Script](topics/small-seal-script.md) topic from UTC/WG2 registry manifests and WG2 documents N5294, N5306, N5317, N5318, N5344R2, N5348, N5354, and N5355. Added meeting summaries for WG2 \#72 and \#73.
