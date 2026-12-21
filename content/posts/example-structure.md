---
title: "[예시] 구조 확인용 글"
date: 2026-12-21
draft: true
slug: "example-structure"
description: "블로그 구조와 문구 블록을 확인하기 위한 예시 글. 공개 빌드에서 제외된다."
categories: ["AI 퀀트"]
series: ["100만 원으로 AI 퀀트 만들기"]
seriesOrder: 0
tags: ["예시"]
investDisclaimer: true
coupangDisclosure: true
---

이 글은 **draft: true** 라서 공개 사이트에는 나오지 않습니다.
`hugo server -D` 로 미리보기할 때만 보입니다.

## 머리말 설정으로 자동 들어가는 문구

위쪽 두 상자는 머리말의 `investDisclaimer: true`, `coupangDisclosure: true` 때문에 자동으로 들어갔습니다.

## 본문 중간에 직접 넣는 방법 (단축코드)

{{< invest-disclaimer >}}

{{< coupang-disclosure >}}

## 숫자 표시 예

{{< unverified >}}탐색 단계 결과{{< /unverified >}} 연 수익률 약 X% (수수료·세금 반영)
