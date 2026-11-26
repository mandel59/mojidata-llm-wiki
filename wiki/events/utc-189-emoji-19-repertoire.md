---
type: Event
title: "UTC #189 Unicode 19.0のemoji repertoire採択"
description: "UTC #189が新文字4件と方向付きRGI ZWJ sequence 1件をUnicode 19.0向けに採択した。"
slug: utc-189-emoji-19-repertoire
date: "2026-10-27"
bodies: [UTC]
documents: [utc-l2-26-232, utc-l2-26-237, utc-l2-26-269, utc-l2-26-270, utc-l2-26-271, utc-l2-26-272, utc-l2-26-273]
topics: [emoji-repertoire-proposals, emoji-interoperability-and-intake]
meetings: [utc-meeting-189]
status: adopted
tags: [event, utc, emoji, unicode-19, zwj]
timestamp: "2026-11-26T00:00:00+09:00"
---

# UTC \#189 Unicode 19.0のemoji repertoire採択

## 概要

[UTC \#189 議事録草案](../documents/utc-l2-26-232.md) は189-C33とC34で、Unicode 19.0向けに絵文字4文字と方向付き RGI ZWJ sequence 1件を採択したと記録する。

## 背景

[改訂 ESR 勧告](esr-189-four-characters-directional-zwj-recommendations.md) は EYES LOOKING RIGHT を独立文字案から sequence 案に変更していた。

## 結果

- 189-C33は U+1FA7F ORNATE BOTTLE、U+1FACB ORCHID、U+1FACA VULTURE、U+1F6DA INUKSHUK を採択。
- 189-C34は `1F440 200D 27A1 FE0F`（eyes looking right）を `RGI_Emoji_ZWJ_Sequence` として採択。

## 影響範囲

189-A93〜A94は pipeline と chart 用画像の準備を指示した。189-A95は既存 EYES の CLDR short name を EYES LOOKING LEFT に変更する依頼である。文字名と CLDR short name の扱いは別項目として議事録に記録されている。

## 関連ページ

- [Emoji Repertoire Proposals](../topics/emoji-repertoire-proposals.md)
- [UTC Meeting \#189](../meetings/utc/utc-meeting-189.md)

## 出典

- `utc-l2-26-232` - <https://www.unicode.org/L2/L2026/26232.htm#189-C33>、<https://www.unicode.org/L2/L2026/26232.htm#189-C34>、<https://www.unicode.org/L2/L2026/26232.htm#189-A95>
