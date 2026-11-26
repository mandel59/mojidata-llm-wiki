---
type: Event
title: "ESR UTC #189: 4 new characters and a directional ZWJ sequence"
description: L2/26-237RがEYES LOOKING RIGHTを新文字案からZWJ sequenceへ変更し、4新文字と合わせて勧告した。
slug: esr-189-four-characters-directional-zwj-recommendations
date: 2026-10-27
bodies: [UTC]
status: recommended
documents: [utc-l2-26-237, utc-l2-26-237r, utc-l2-26-269, utc-l2-26-270, utc-l2-26-271, utc-l2-26-272, utc-l2-26-273]
topics: [emoji-repertoire-proposals, emoji-interoperability-and-intake]
meetings: [utc-meeting-189]
tags: [event, emoji, zwj, recommendation]
timestamp: "2026-11-03T00:00:00+09:00"
events: [utc-189-emoji-19-repertoire]
---

# ESR UTC \#189: 4 new characters and a directional ZWJ sequence

## 概要

ESRの改訂reportは、Unicode 19.0向けの5 emoji候補を「新文字4件と、既存文字からなるRGI ZWJ sequence 1件」に分けて勧告する。EYES LOOKING RIGHTが初版の独立文字案からdirectional sequenceへ変わった節目である。

## 背景

[L2/26-269](../documents/utc-l2-26-269.md) は右向きの視線の用途を提案した。report初版は新規コードポイントを案内していた。

## 結果

[L2/26-237R](../documents/utc-l2-26-237.md) の具体的な文案は、EYES LOOKING RIGHTを `1F440 200D 27A1 FE0F` で表す。残る4件は新文字の勧告で、対応するコード位置・proposalはreport pageに集約した。[189-C]は文案であり、UTCの確定済みconsensus番号ではない。

## 影響範囲

[Emoji Repertoire Proposals](../topics/emoji-repertoire-proposals.md) では、emojiの追加件数と新規コードポイントの数を区別する。既存👀のCLDR short nameをEYES LOOKING LEFTに変更する依頼案も、このdirectional pairの文脈にある。

会合への反映は [UTC の emoji 採択](utc-189-emoji-19-repertoire.md) を参照。

## 関連ページ

- [UTC Meeting \#189](../meetings/utc/utc-meeting-189.md)
- [Emoji Interoperability and Intake](../topics/emoji-interoperability-and-intake.md)

## 出典

- `utc-l2-26-237r` - <https://www.unicode.org/L2/L2026/26237r-esr-report-utc-189.pdf>（registry date: 2026-10-27）
- `utc-l2-26-237` - <https://www.unicode.org/L2/L2026/26237-esr-report-utc-189.pdf>（初版、registry date: 2026-10-23）
