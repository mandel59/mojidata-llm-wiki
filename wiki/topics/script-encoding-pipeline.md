---
type: Topic
title: Script Encoding Pipeline
description: "UTC #187 SEW report を入口にした script proposal の provisional assignment、保留、安定性論点。"
slug: script-encoding-pipeline
bodies: [UTC, WG2]
documents: [utc-l2-13-116, utc-l2-20-180, utc-l2-21-209, utc-l2-22-073, utc-l2-22-222, utc-l2-23-203, utc-l2-24-246, utc-l2-24-273, utc-l2-26-050r, utc-l2-26-092, utc-l2-26-093, utc-l2-26-100, utc-l2-26-151, utc-l2-26-158, utc-l2-26-160r, utc-l2-26-161, utc-l2-26-015r, utc-l2-26-028r, utc-l2-26-040r2, utc-l2-26-065, utc-l2-26-079, utc-l2-26-087, utc-l2-26-088, utc-l2-26-089, utc-l2-26-090, utc-l2-26-091, utc-l2-26-113, utc-l2-26-114, utc-l2-26-117, utc-l2-26-118, utc-l2-26-119, utc-l2-26-120, utc-l2-26-129, utc-l2-26-131, utc-l2-26-132, utc-l2-26-137, utc-l2-26-144, pri-554, utc-l2-25-131, wg2-n5310r, wg2-n5340, wg2-n5354, wg2-n5361r, wg2-n5362, wg2-n5365, wg2-n5368, utc-l2-26-181r, utc-l2-26-207, utc-l2-26-220, utc-l2-26-221, utc-l2-26-222, utc-l2-26-223, utc-l2-26-224, utc-l2-26-225, utc-l2-26-208, utc-l2-26-227, utc-l2-26-229, utc-l2-26-230, utc-l2-26-243, utc-l2-26-244, utc-l2-26-245, utc-l2-26-246, utc-l2-26-247, utc-l2-26-248, utc-l2-26-249, utc-l2-26-252, utc-l2-26-257, utc-l2-26-258, utc-l2-26-239, utc-l2-26-219, utc-l2-26-242, utc-l2-26-232]
topics: [unicode-18-change-sources, unicode-properties-and-algorithms, indic-script-notation-and-rendering, maya-hieroglyph-encoding, shaaldaa-script, dai-xaau-script, leke-script, kore-sebeli-script, nti-script, iso-10646-edition-and-code-charts]
meetings: [utc-meeting-187, utc-meeting-188, wg2-meeting-72, wg2-meeting-73, utc-meeting-189]
status: active
tags: [script, proposal, encoding, utc, unicode-18, stability]
timestamp: "2026-11-03T00:00:00+09:00"
events: [sew-189-script-provisional-assignment-recommendations, utc-189-script-provisional-assignments, utc-189-unicode-19-plan-and-repertoire]
---

# Script Encoding Pipeline

## 概要

Script Encoding Pipeline は、script / character proposals が UTC で provisional assignment、保留、再提案、property / glyph correction に分かれて進む過程を追う topic である。UTC \#187 の [L2/26-100](../documents/utc-l2-26-100.md) に加え、UTC \#188 の [L2/26-158](../documents/utc-l2-26-158.md) と [minutes](../documents/utc-l2-26-151.md) を比較し、working group recommendation と UTC decision を分離する。

この topic は特定 script の解説ではなく、SEW report と WG2 recommendations を decision hub として、どの proposal がどの条件で先へ進むかを読むための入口である。

## 経緯

| 日付 | Body | 文書 | できごと |
| --- | --- | --- | --- |
| 2013-05-07 | UTC / WG2 | [L2/13-116](../documents/utc-l2-13-116.md) | Erich Fickle / Martin Hosken が Eastern Pwo Karen 用 Leke script の revised proposal を提出した。 |
| 2020-07-20 | UTC | [L2/20-180](../documents/utc-l2-20-180.md) | Mohamed Bentoura Bangoura が KORE SEBELI / Wakara script の initial proposal を 106 characters で提出した。 |
| 2022-03-18 | UTC | [L2/22-073](../documents/utc-l2-22-073.md) | Charles L. Riley が African scripts implementation status report で encoded / unencoded scripts の support と proposal evidence needs を整理した。 |
| 2023-09-21 | UTC | [L2/23-203](../documents/utc-l2-23-203.md) | Oreen Yousuf らが African scripts status report で N'ti や KORE SEBELI などの unencoded scripts の usage / implementation status を整理した。 |
| 2024-10-28 | UTC | [L2/24-246](../documents/utc-l2-24-246.md) | Mohamed Bentoura Bangoura が KORE SEBELI proposal を 95 characters model に再編した。 |
| 2024-12-23 | UTC | [L2/24-273](../documents/utc-l2-24-273.md) | Kirk Miller が Initial Teaching Alphabet 専用小文字13字を提案し、既存文字の glyph variant と独立符号化対象を分離した。 |
| 2025-04-14 | UTC | [L2/25-131](../documents/utc-l2-25-131.md) | Historic alchemical symbols proposal が提出された。 |
| 2025-06-16 | WG2 | [WG2 N5310R](../documents/wg2-n5310r.md) | China NB が Tai Xaau / Dai Xaau script 76 characters の revised proposal を提出した。 |
| 2025-06-26 | WG2 | [WG2 N5340](../documents/wg2-n5340.md) | Dao Jie / Qi Ziyuan が WG2 \#72 で Tai Xaau proposal presentation を提出した。 |
| 2025-06-27 | WG2 | [WG2 N5304](../documents/wg2-n5304.md) | WG2 \#72 M72.15 が Dai Xaau proposal の progress を note し、authors に継続作業を促した。 |
| 2026-01-15 | UTC | [L2/26-028R](../documents/utc-l2-26-028r.md) | Oreen Yousuf / Ibrahima Ceesay が N'ti preliminary proposal を提出した。 |
| 2026-02-09 | UTC | [L2/26-065](../documents/utc-l2-26-065.md) | LATIN SMALL LETTER ZH proposal が提出された。 |
| 2026-03-09 | UTC | [L2/26-079](../documents/utc-l2-26-079.md) | Romance dialectological atlas additions proposal が提出された。 |
| 2026-04-13 | UTC | [L2/26-087](../documents/utc-l2-26-087.md), [L2/26-088](../documents/utc-l2-26-088.md), [L2/26-090](../documents/utc-l2-26-090.md), [L2/26-091](../documents/utc-l2-26-091.md) | N'ti script、Khmer Candrabindu、Hebrew elongated geresh、Mongolian standardized variants deprecation proposals が登録された。 |
| 2026-04-13 | UTC | [L2/26-113](../documents/utc-l2-26-113.md), [L2/26-114](../documents/utc-l2-26-114.md) | Biswajit Mandal が Kannada / Devanagari の language-specific marks を提案した。 |
| 2026-04-13 | UTC | [L2/26-040R2](../documents/utc-l2-26-040r2.md) | Oreen Yousuf / Daniel Yacob が Shaaldaa revised proposal を提出した。 |
| 2026-04-13 | UTC | [L2/26-089](../documents/utc-l2-26-089.md), [L2/26-117](../documents/utc-l2-26-117.md), [L2/26-118](../documents/utc-l2-26-118.md), [L2/26-119](../documents/utc-l2-26-119.md) | Belarusian Ruble sign、Catholic Albanian edhe、modifier capital Y、Arabic Waw with Ring proposal が登録された。 |
| 2026-04-13 | UTC | [L2/26-050R](../documents/utc-l2-26-050r.md) | Mohamed Bentoura Bangoura が KORE SEBELI version 12 を 93 / 91 count の revised proposal として提出した。 |
| 2026-04-17 | UTC | [L2/26-100](../documents/utc-l2-26-100.md) | SEW が UTC \#187 に script proposal recommendations を提出した。 |
| 2026-04-17 | UTC | [L2/26-015R](../documents/utc-l2-26-015r.md) | Boubacar Diakite / Neil Patel が N'ko Phonetic Extensions for Bambara revised proposal を提出した。 |
| 2026-04-21/23 | UTC | [L2/26-093](../documents/utc-l2-26-093.md) | UTC \#187 minutes が SEW report を Unicode 18.0 beta review の処理対象にした。 |
| 2026-05-14 | UTC | [L2/26-129](../documents/utc-l2-26-129.md), [L2/26-131](../documents/utc-l2-26-131.md), [L2/26-132](../documents/utc-l2-26-132.md) | UTC \#188 候補として Leke、Kannada Samavedic svara markers、[KORE SEBELI Script](kore-sebeli-script.md) が登録された。 |
| 2026-06-09 | UTC | [L2/26-137](../documents/utc-l2-26-137.md) | LTR joining scripts に対する Joining_Type property の解釈問題が提出された。 |
| 2026-06-09 | UTC | [L2/26-144](../documents/utc-l2-26-144.md) | Medievalist / Tlahuica と historical Khakas 用に I / i 由来の2 casing pairs、4文字を提案した。 |
| 2026-06-26 | WG2 | [WG2 N5354](../documents/wg2-n5354.md) | WG2 \#73 が Amendment 1 project、first amendment additions、Sirmauri / Leke / Proto-Cuneiform / Mwangwego / Shaaldaa などの script additions、Maya review request を勧告した。 |
| 2026-07-07 | PRI | [PRI \#554](../documents/pri-554.md) | UAX \#24 Revision 40 public review が close し、Script property と ISO 15924 mixed-script script codes の documentation update が Unicode 18.0 finalization に接続した。 |
| 2026-07-27/30 | UTC | [L2/26-158](../documents/utc-l2-26-158.md), [L2/26-151](../documents/utc-l2-26-151.md) | SEW recommendations を UTC \#188 が選択的に処理。KORE SEBELI、Ndiko Jonam、N’ti は保留し、複数の character / symbol proposals を provisional assignment へ進めた。 |
| 2026-08-11 | UTC | [L2/26-207](../documents/utc-l2-26-207.md), [L2/26-208](../documents/utc-l2-26-208.md) | Mongolian shaping guidance と Vithkuqi annotations を登録。 |
| 2026-09-16 | Unicode | Unicode 18.0.0 | Final new scripts は Proto-Cuneiform numerals、Jurchen、Seal の 3 つ。Chisoi は Unicode 19.0 へ延期。 |
| 2026-10-09 | UTC | [L2/26-181R](../documents/utc-l2-26-181r.md), [L2/26-221](../documents/utc-l2-26-221.md), [L2/26-222](../documents/utc-l2-26-222.md) | Jain Nagari の2記号と Kham Dom Pa’O の3字を追加する提案が登録された。 |
| 2026-10-09 | UTC | [L2/26-223](../documents/utc-l2-26-223.md), [L2/26-224](../documents/utc-l2-26-224.md) | Wei Rma 69字、Wagindara 39字の改訂提案が登録された。 |
| 2026-10-09 | UTC | [L2/26-220](../documents/utc-l2-26-220.md), [L2/26-225](../documents/utc-l2-26-225.md) | Big5 double arcs と turned dotless i を提案。 |
| 2026-10-12/13 | UTC | L2/26-227、229、230、243–246、248–249、252、257–258 | Arabic / Latin / Cyrillic 追加、Quikscript・Kadu・Zou、Turkestan Brāhmī の新規・再提案。採択は後続記録で確認する。 |

## 主な論点

### Provisional assignment に進む proposal

[L2/26-100](../documents/utc-l2-26-100.md) は、[LATIN SMALL LETTER ZH](../documents/utc-l2-26-065.md)、[MODIFIER LETTER CAPITAL Y](../documents/utc-l2-26-118.md)、[Romance dialectology symbols](../documents/utc-l2-26-079.md)、[Catholic Albanian letter edhe](../documents/utc-l2-26-117.md)、[Belarusian Ruble sign](../documents/utc-l2-26-089.md)、[Alchemical Symbol Retort-2](../documents/utc-l2-25-131.md) などを先へ進める。これらは個別 proposal の evidence と、SEW report の recommendation を合わせて確認する。

### Glyph correction と confusables

[L2/26-119](../documents/utc-l2-26-119.md) / [L2/26-120](../documents/utc-l2-26-120.md) の Arabic Letter Waw With Ring では、U+06C4 の glyph correction だけでなく U+06C4 / U+1EE85 の confusables と cross-reference update が扱われた。glyph change は chart issue に見えるが、security data や cross-reference に連鎖する場合がある。

### Encoding model が未決の script

Ndiko Jonam / Luo Lakeside、[N'ti Script](nti-script.md)、[N'ko Bambara](../documents/utc-l2-26-015r.md)、Brahmi virama minimization などは、joining model、positional forms、productive mechanism、stability の未解決点がある。SEW は、文字集合の必要性だけでなく text model が既存 Unicode behavior と整合するかを見ている。

[Dai Xaau Script](dai-xaau-script.md) は WG2 側の proposal chain で、Tai Viet からの disunification と visual-order encoding model が中心論点である。WG2 \#72 M72.15 は progress note に留まり、後続の `WG2 N5368` が supplementary materials を提出しているため、採択済み repertoire としては扱わない。

### Stability と backwards compatibility

[Mongolian standardized variants](../documents/utc-l2-26-091.md) の扱いは、既存 standardized variation sequences を削除せず、後方互換性を保つ revised proposal を求める方向である。Script pipeline では、新規 encoding と同じくらい既存 encoded text の安定性が重視される。

### UTC \#188 候補の新規 script / notation proposals

UTC \#187 後には、[L2/26-113](../documents/utc-l2-26-113.md) Kannada diacritics、[L2/26-114](../documents/utc-l2-26-114.md) Devanagari vowel length mark、[L2/26-129](../documents/utc-l2-26-129.md) [Leke](leke-script.md)、[L2/26-132](../documents/utc-l2-26-132.md) [KORE SEBELI](kore-sebeli-script.md)、[L2/26-131](../documents/utc-l2-26-131.md) Kannada Samavedic svara markers が登録された。UTC \#188 minutes では KORE SEBELI は character names revision のため延期、Ndiko Jonam / N’ti は IP clarification 待ち、Samavedic markers は追加 user confirmation 待ちとなった。

SEW が provisional assignment を勧告しても UTC がそのまま採択するとは限らない。`SEW-188-C1` と UTC minutes の `188-C1` のように番号体系も別であるため、final status は UTC consensus / action item を参照する。

### Unicode 18.0 final repertoire boundary

Unicode 18.0 beta の Chisoi 40 characters は [L2/26-160R](../documents/utc-l2-26-160r.md) と UTC 188-C2 により approval が revert され、Unicode 19.0 target の provisional assignment に戻った。Final 18.0 の new-script list は Proto-Cuneiform numerals、Jurchen、Seal であり、beta list を pipeline の採択結果として扱わない。

[KORE SEBELI Script](kore-sebeli-script.md) は 2020 年から続く proposal chain であり、106 characters から 95 characters、さらに 2026 年 version 12 の 93 / 91 count へ repertoire が変化している。単発の UTC \#188 候補ではなく、repertoire count と atomic dotted-letter model の安定化を確認する必要がある。

### WG2 \#73 と Amendment 1

[WG2 N5354](../documents/wg2-n5354.md) は、[WG2 N5362](../documents/wg2-n5362.md) / [WG2 N5361R](../documents/wg2-n5361r.md) をもとに ISO/IEC 10646 7th edition Amendment 1 project を始めるよう勧告した。SEI liaison report [WG2 N5365](../documents/wg2-n5365.md) は、WG2 submissions と Unicode SEW submissions の pipeline を俯瞰する入口である。

### Joining_Type for LTR scripts

[L2/26-137](../documents/utc-l2-26-137.md) は、[N'ti Script](nti-script.md) や Ndiko Jonam のような joining left-to-right scripts を前提に、Joining_Type `L` / `R` の semantics を整理する必要を示す。これは個別 script proposal ではなく、future script encoding の property model を先に決める論点である。

### Script property documentation

[PRI \#554](../documents/pri-554.md) の UAX \#24 Revision 40 は、`Script` / `Script_Extensions` property と ISO 15924 mixed-script script codes の関係を説明する documentation update である。これは script proposal の採択決定ではなく、encoded script が property values、aliases、regex、identifier processing に現れる後段の layer として読む。

### 2026-10-09 登録分の encoding model と scope

[Wei Rma](../documents/utc-l2-26-223.md) は従来の Abugida model を alphabet として再整理し、letters / marks と二層の syllable structure を記述する。[Wagindara](../documents/utc-l2-26-224.md) は Mongolian 由来でも独立した graphemic joining script を提案する。一方、[Mongolian](../documents/utc-l2-26-207.md) は既存 block の writing-system tagging / shaping guidance を求める案件である。

[turned dotless i](../documents/utc-l2-26-225.md) は既存 Soft_Dotted property の変更を避ける新文字案、[Big5 double arcs](../documents/utc-l2-26-220.md) は legacy conversion の情報保持、[Vithkuqi](../documents/utc-l2-26-208.md) は新文字追加を伴わない注釈修正である。いずれも登録された提案であり、UTC の採否・assignment は後続の一次記録で確認する。

## UTC \#189 の審議入口

[SEW report](../documents/utc-l2-26-239.md) と [新script 勧告 event](../events/sew-189-script-provisional-assignment-recommendations.md) が最新版への入口。Zou / Kadu / Quikscript / Wagindara の追加証拠、Wei Rma の model review、Indic properties、Leibniz symbols の再勧告も含む。新しく作られた script のデジタル利用支援は [L2/26-219](../documents/utc-l2-26-219.md) の script packages feasibility 案で別に扱う。会合後は [新規4 script の暫定割当](../events/utc-189-script-provisional-assignments.md) と [UTC \#189 議事録草案](../documents/utc-l2-26-232.md) から、暫定割当・19.0収録・継続審議を追う。

## SEIの提案支援活動

[SEI liaison report L2/26-242](../documents/utc-l2-26-242.md) は、今後のproposal改訂・preliminary research・font支援を示す。proposalの支援計画はSEWのreview勧告やUTCのprovisional assignmentと区別する。

## 関連文書

- [L2/26-258](../documents/utc-l2-26-258.md) - Dr. T Marvin Zou が Zou / Zoulai script と numerals の符号化を提案する。

- [L2/26-257](../documents/utc-l2-26-257.md) - Kadu Than Naing が Kadu language 用の Asak kyeing を符号化する案を提出する。

- [L2/26-252](../documents/utc-l2-26-252.md) - Francesco Catoni が North / South Turkestan Brāhmī を既存 Brahmi block 内で扱う preliminary proposal を提出する。

- [L2/26-249](../documents/utc-l2-26-249.md) - Biswajit Mandal が DEVANAGARI DOUBLE SEPARATOR 1文字を提案する。

- [L2/26-248](../documents/utc-l2-26-248.md) - Biswajit Mandal が Jain Nagari などの Sanskrit / Prakrit 写本に使う3 signs を提案する。

- [L2/26-247](../documents/utc-l2-26-247.md) - Roozbeh Pournader が UTC 159-A81 に対応し、Core Specification の cedilla / comma rendering 説明を修正するよう報告する。

- [L2/26-246](../documents/utc-l2-26-246.md) - Denis Moyogo Jacquerye が LATIN CAPITAL LETTER TURNED W 1文字を再提案する。

- [L2/26-245](../documents/utc-l2-26-245.md) - Yoram Meroz と Karl Pentzlin が Yahgan / Ona の記録に使う Ellis’s Phonotypic Alphabet 拡張8文字を提案する。

- [L2/26-244](../documents/utc-l2-26-244.md) - Kirk Miller が South Slavic の音声・方言表記に使う Cyrillic modifier letters 6文字を提案する。

- [L2/26-243](../documents/utc-l2-26-243.md) - Karl Pentzlin が Kingsley Read の Quikscript を Shavian から独立した script として符号化する案を提出する。

- [L2/26-230](../documents/utc-l2-26-230.md) - Karl Pentzlin が Benjamin Franklin の reformed alphabet の未符号化 Latin letters 4文字を再提案する。

- [L2/26-229](../documents/utc-l2-26-229.md) - Rikza F. Sh. が特殊な Indo-Pak mushaf の tajwīd・waqf・補助注記に使う Arabic characters 26文字を提案する。

- [L2/26-227](../documents/utc-l2-26-227.md) - Tatar・Bashkir の yaña imlâ、Arabic-script Nogai、中国の Tatar 出版物で使う1文字を再提案する。

- [L2/26-208](../documents/utc-l2-26-208.md) - Unicode request for Vithkuqi annotations II。

- [L2/26-225](../documents/utc-l2-26-225.md) - Unicode request for turned dotless i。

- [L2/26-224](../documents/utc-l2-26-224.md) - Proposal to encode Wagindara in the UCS。

- [L2/26-223](../documents/utc-l2-26-223.md) - Proposal to encode Wei Rma in the UCS。

- [L2/26-222](../documents/utc-l2-26-222.md) - Proposal to encode Myanmar letters for Kham Dom Pa'O。

- [L2/26-221](../documents/utc-l2-26-221.md) - Proposal to encode the Devanagari Correction Mark for Vowel Signs。

- [L2/26-220](../documents/utc-l2-26-220.md) - Proposal to Encode 4 Unencoded Big5 ETen Extension Box Drawing Characters。

- [L2/26-207](../documents/utc-l2-26-207.md) - Resolving Cross-Writing-System Ambiguity in Mongolian Script。

- [L2/26-181R](../documents/utc-l2-26-181r.md) - Proposal to encode the Devanagari Sign Final Anusvara in Unicode (revised)。

- [L2/26-100](../documents/utc-l2-26-100.md) - SEW recommendations for UTC \#187。
- [L2/26-161](../documents/utc-l2-26-161.md) - SEI liaison が支援済み・開発中の script proposals を区別して報告。
- [L2/26-092](../documents/utc-l2-26-092.md) - UTC \#187 Agenda。
- [L2/26-093](../documents/utc-l2-26-093.md) - UTC \#187 Meeting Minutes。
- [L2/26-040R2](../documents/utc-l2-26-040r2.md) - Shaaldaa revised proposal。
- [L2/26-065](../documents/utc-l2-26-065.md) - LATIN SMALL LETTER ZH proposal。
- [L2/26-079](../documents/utc-l2-26-079.md) - Romance dialectological atlas additions。
- [L2/26-015R](../documents/utc-l2-26-015r.md) - N'ko Phonetic Extensions for Bambara。
- [L2/26-087](../documents/utc-l2-26-087.md) - N'ti script proposal。
- [L2/26-088](../documents/utc-l2-26-088.md) - Khmer Candrabindu proposal。
- [L2/26-089](../documents/utc-l2-26-089.md) - Belarusian Ruble sign proposal。
- [L2/26-090](../documents/utc-l2-26-090.md) - Hebrew elongated geresh proposal。
- [L2/26-091](../documents/utc-l2-26-091.md) - Mongolian standardized variants deprecation proposal。
- [L2/26-113](../documents/utc-l2-26-113.md) - Four Diacritic Marks of Kannada。
- [L2/26-114](../documents/utc-l2-26-114.md) - Devanagari Vowel Length Mark。
- [L2/26-117](../documents/utc-l2-26-117.md) - Catholic Albanian letter edhe proposal。
- [L2/26-118](../documents/utc-l2-26-118.md) - modifier capital Y proposal。
- [L2/26-119](../documents/utc-l2-26-119.md), [L2/26-120](../documents/utc-l2-26-120.md) - Arabic Waw with Ring glyph correction。
- [L2/13-116](../documents/utc-l2-13-116.md) - Leke script の 2013 年 revised proposal。
- [L2/20-180](../documents/utc-l2-20-180.md), [L2/21-209](../documents/utc-l2-21-209.md), [L2/22-222](../documents/utc-l2-22-222.md) - KORE SEBELI / Wakara script の 106-character proposal chain。
- [L2/22-073](../documents/utc-l2-22-073.md) - African scripts implementation status report。
- [L2/23-203](../documents/utc-l2-23-203.md) - African scripts usage / implementation status report。
- [L2/24-246](../documents/utc-l2-24-246.md) - KORE SEBELI proposal の 95-character 版。
- [L2/26-050R](../documents/utc-l2-26-050r.md) - KORE SEBELI version 12 revised proposal。
- [L2/26-028R](../documents/utc-l2-26-028r.md) - N'ti preliminary proposal。
- [L2/26-129](../documents/utc-l2-26-129.md) - Leke script proposal。
- [L2/26-131](../documents/utc-l2-26-131.md) - Samavedic svara markers in Kannada。
- [L2/26-132](../documents/utc-l2-26-132.md) - KORE SEBELI script proposal。
- [L2/26-137](../documents/utc-l2-26-137.md) - Joining_Type for left-to-right scripts。
- [L2/26-144](../documents/utc-l2-26-144.md) - I / i 由来の Latin orthographic pairs proposal。
- [L2/26-151](../documents/utc-l2-26-151.md) - UTC \#188 final decisions。
- [L2/26-158](../documents/utc-l2-26-158.md) - SEW recommendations to UTC \#188。
- [L2/26-160R](../documents/utc-l2-26-160r.md) - Chisoi postponement と final release recommendations。
- [PRI \#554](../documents/pri-554.md) - UAX \#24 Unicode Script Property Revision 40 public review。
- [L2/25-131](../documents/utc-l2-25-131.md) - historic alchemical symbols proposal。
- [WG2 N5310R](../documents/wg2-n5310r.md) - Tai Xaau / Dai Xaau script revised proposal。
- [WG2 N5340](../documents/wg2-n5340.md) - Tai Xaau proposal presentation。
- [WG2 N5354](../documents/wg2-n5354.md) - WG2 \#73 recommendations。
- [WG2 N5361R](../documents/wg2-n5361r.md) - provisionally assigned future repertoire。
- [WG2 N5362](../documents/wg2-n5362.md) - ISO/IEC 10646 7th edition Amendment 1 project proposal。
- [WG2 N5365](../documents/wg2-n5365.md) - SEI liaison contribution。
- [WG2 N5368](../documents/wg2-n5368.md) - Dai Xaau supplementary materials。

## 関連トピック

- [Unicode 18.0 Change Sources](unicode-18-change-sources.md)
- [Unicode Release Coordination and Publication](unicode-release-coordination-and-publication.md)
- [Unicode Properties and Algorithms](unicode-properties-and-algorithms.md)
- [Indic Script Notation and Rendering](indic-script-notation-and-rendering.md)
- [Maya Hieroglyph Encoding](maya-hieroglyph-encoding.md)
- [Shaaldaa Script](shaaldaa-script.md)
- [Dai Xaau Script](dai-xaau-script.md)
- [Leke Script](leke-script.md)
- [KORE SEBELI Script](kore-sebeli-script.md)
- [N'ti Script](nti-script.md)
- [ISO/IEC 10646 Edition and Code Charts](iso-10646-edition-and-code-charts.md)

## 出典

- `utc-l2-26-161` - <https://www.unicode.org/L2/L2026/26161-sei-liaison-report-utc188.pdf>
- `utc-l2-26-100` - <https://www.unicode.org/L2/L2026/26100-sew-report-utc187.pdf>
- `utc-l2-22-073` - <https://www.unicode.org/L2/L2022/22073-african-script-status.pdf>
- `utc-l2-23-203` - <https://www.unicode.org/L2/L2023/23203-update-african-scripts.pdf>
- `utc-l2-26-028r` - <https://www.unicode.org/L2/L2026/26028r-nti-proposal.pdf>
- `utc-l2-26-040r2` - <https://www.unicode.org/L2/L2026/26040r2-shaaldaa-proposal.pdf>
- `utc-l2-26-065` - <https://www.unicode.org/L2/L2026/26065-zh-ligature.pdf>
- `utc-l2-26-079` - <https://www.unicode.org/L2/L2026/26079-dialectological-atlas-additions.pdf>
- `utc-l2-26-015r` - <https://www.unicode.org/L2/L2026/26015r-nko-phonetic-extensions.pdf>
- `utc-l2-26-087` - <https://www.unicode.org/L2/L2026/26087-nti-proposal.pdf>
- `utc-l2-26-088` - <https://www.unicode.org/L2/L2026/26088-khmer-candrabindu.pdf>
- `utc-l2-26-089` - <https://www.unicode.org/L2/L2026/26089-belarusian-ruble-sign.pdf>
- `utc-l2-26-090` - <https://www.unicode.org/L2/L2026/26090-elongated-geresh.pdf>
- `utc-l2-26-091` - <https://www.unicode.org/L2/L2026/26091-mongolian-std-variants.pdf>
- `utc-l2-26-113` - <https://www.unicode.org/L2/L2026/26113-kannada-diacritics.pdf>
- `utc-l2-26-114` - <https://www.unicode.org/L2/L2026/26114-devanagari-vowel-length-mark.pdf>
- `utc-l2-26-117` - <https://www.unicode.org/L2/L2026/26117-catholic-albanian-edhe.pdf>
- `utc-l2-26-118` - <https://www.unicode.org/L2/L2026/26118-modifier-capital-y.pdf>
- `utc-l2-26-119` - <https://www.unicode.org/L2/L2026/26119-arabic-letter-waw-with-ring-within.pdf>
- `utc-l2-26-120` - <https://www.unicode.org/L2/L2026/26120-waw-ring-glyph-change.pdf>
- `utc-l2-13-116` - <https://www.unicode.org/L2/L2013/13116-leke-revised.pdf>
- `utc-l2-20-180` - <https://www.unicode.org/L2/L2020/20180-kore.pdf>
- `utc-l2-21-209` - <https://www.unicode.org/L2/L2021/21209-kore-sebeli.pdf>
- `utc-l2-22-222` - <https://www.unicode.org/L2/L2022/22222-kore-sebeli.pdf>
- `utc-l2-24-246` - <https://www.unicode.org/L2/L2024/24246-kore-sebeli.pdf>
- `utc-l2-26-050r` - <https://www.unicode.org/L2/L2026/26050r-kore-sebeli-proposal.pdf>
- `utc-l2-26-129` - <https://www.unicode.org/L2/L2026/26129-leke-proposal.pdf>
- `utc-l2-26-131` - <https://www.unicode.org/L2/L2026/26131-samavedic-svara-markers.pdf>
- `utc-l2-26-132` - <https://www.unicode.org/L2/L2026/26132-kore-sebeli-proposal.pdf>
- `utc-l2-26-137` - <https://www.unicode.org/L2/L2026/26137-left-right.pdf>
- `pri-554` - <https://www.unicode.org/review/pri554/>
- `utc-l2-25-131` - <https://www.unicode.org/L2/L2025/25131-alchemical-symbols.pdf>
- `wg2-n5310r` - <https://www.unicode.org/wg2/docs/n5310R-ProposaltoEncodeTaiXaauScript.pdf>
- `wg2-n5340` - <https://www.unicode.org/wg2/docs/n5340-Presentation-ProposalTaiXaauScript.pdf>
- `wg2-n5354` - <https://www.unicode.org/wg2/docs/n5354-Mtg73-Paris-Recs-rev5.pdf>
- `wg2-n5361r` - <https://www.unicode.org/wg2/docs/n5361R-ProvisionnallyAssigned.pdf>
- `wg2-n5362` - <https://www.unicode.org/wg2/docs/n5362-proposal_to_start_new_amendment_of_10646.pdf>
- `wg2-n5365` - <https://www.unicode.org/wg2/docs/n5365-SEILiaisonReport-June2026_WG2.pdf>
- `wg2-n5368` - <https://www.unicode.org/wg2/docs/n5368-SupplementaryMaterialsDaiXaauScript.pdf>
- `utc-l2-26-181r` - <https://www.unicode.org/L2/L2026/26181r-final-anusvara.pdf>
- `utc-l2-26-207` - <https://www.unicode.org/L2/L2026/26207-mongolian.pdf>
- `utc-l2-26-220` - <https://www.unicode.org/L2/L2026/26220-box-drawing.pdf>
- `utc-l2-26-221` - <https://www.unicode.org/L2/L2026/26221-devanagari-correction-mark.pdf>
- `utc-l2-26-222` - <https://www.unicode.org/L2/L2026/26222-kham-dom.pdf>
- `utc-l2-26-223` - <https://www.unicode.org/L2/L2026/26223-wei-rma.pdf>
- `utc-l2-26-224` - <https://www.unicode.org/L2/L2026/26224-wagindara.pdf>
- `utc-l2-26-225` - <https://www.unicode.org/L2/L2026/26225-turned-dotless-i.pdf>
- `utc-l2-26-208` - <https://www.unicode.org/L2/L2026/26208-vithkuqi-annotations.pdf>
- `utc-l2-26-227` - <https://www.unicode.org/L2/L2026/26227-alef-maksura-with-comma-above.pdf>
- `utc-l2-26-229` - <https://www.unicode.org/L2/L2026/26229-indo-pak-mushafs.pdf>
- `utc-l2-26-230` - <https://www.unicode.org/L2/L2026/26230-benjaminfranklin.pdf>
- `utc-l2-26-243` - <https://www.unicode.org/L2/L2026/26243-quikscript.pdf>
- `utc-l2-26-244` - <https://www.unicode.org/L2/L2026/26244-cyrillic-modifier-letters.pdf>
- `utc-l2-26-245` - <https://www.unicode.org/L2/L2026/26245-yahgan-ona.pdf>
- `utc-l2-26-246` - <https://www.unicode.org/L2/L2026/26246-latin-capital-letter-turned-w.pdf>
- `utc-l2-26-247` - <https://www.unicode.org/L2/L2026/26247-commas-and-cedillas.pdf>
- `utc-l2-26-248` - <https://www.unicode.org/L2/L2026/26248-three-new-characters-devanagari.pdf>
- `utc-l2-26-249` - <https://www.unicode.org/L2/L2026/26249-devanagari-double-separator.pdf>
- `utc-l2-26-252` - <https://www.unicode.org/L2/L2026/26252-turkestan-brahmi.pdf>
- `utc-l2-26-257` - <https://www.unicode.org/L2/L2026/26257-kadu.pdf>
- `utc-l2-26-258` - <https://www.unicode.org/L2/L2026/26258-zou.pdf>
- `utc-l2-26-239` - <https://www.unicode.org/L2/L2026/26239-sew-report-utc189.pdf>（registry date: 2026-10-24）
- `utc-l2-26-219` - <https://www.unicode.org/L2/L2026/26219-supporting-new-scripts.pdf>（registry date: 2026-10-24）
- `utc-l2-26-242` - <https://www.unicode.org/L2/L2026/26242-sei-report-october2026.pdf>（registry date: 2026-10-26）
