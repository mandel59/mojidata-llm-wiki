---
type: Event
title: "UTC #189 segmentation finite automataの採択"
description: "UTC #189がUAX #14 / #29にstate machine実装を記述し、Unicode 19.0のUCDに対応データを加える提案を採択した。"
slug: utc-189-finite-automata-approval
date: "2026-10-26"
bodies: [UTC]
documents: [utc-l2-26-232, utc-l2-26-135, utc-l2-26-217, utc-l2-26-235, pri-555]
topics: [unicode-properties-and-algorithms]
meetings: [utc-meeting-189]
status: adopted
tags: [event, utc, unicode-19, segmentation, finite-automata, ucd]
timestamp: "2026-11-26T00:00:00+09:00"
---

# UTC \#189 segmentation finite automataの採択

## 概要

189-C24は、Unicode 19.0で UAX \#14 / \#29 に state machine による実装を記述し、対応するデータファイルを UCD に加える提案を採択した。

## 背景

[L2/26-135](../documents/utc-l2-26-135.md) が仕様・データ案を示し、[PRI \#555](../documents/pri-555.md) が公開 review を行った。

## 結果

189-A63〜A65は両 UAX の更新とデータ追加を指示する。CSS line breaking の言語非依存 tailorings をデータへ含め、言語依存 tailorings は対象外とした。189-A66〜A67は UAX \#44 への記載の検討と ICU-TC との調整を求め、189-A68は PRI \#555 の終了を指示する。

## 影響範囲

採択と action items の根拠は議事録草案にある。配布対象となるファイルと仕様上の位置付けは Unicode 19.0 の公開版で確認する。

## 関連ページ

- [Properties and Algorithms](../topics/unicode-properties-and-algorithms.md)
- [PRI review終了](utc-189-pri-523-555-556-review-closures.md)
- [UTC Meeting \#189](../meetings/utc/utc-meeting-189.md)

## 出典

- `utc-l2-26-232` - <https://www.unicode.org/L2/L2026/26232.htm#189-C24>、<https://www.unicode.org/L2/L2026/26232.htm#189-A65>
