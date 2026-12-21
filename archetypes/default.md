---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ .Date }}
draft: true
slug: ""            # 주소에 쓸 영문 이름 (예: quant-01-start). 비우면 제목으로 만든다.
description: ""
categories: []        # 예: ["AI 퀀트"]
series: []            # 예: ["100만 원으로 AI 퀀트 만들기"]
seriesOrder: 0        # 연재 안에서 몇 편인지
tags: []
investDisclaimer: false   # 투자 관련 글이면 true → 글 첫머리에 '투자 권유 아님' 문구 자동 삽입
coupangDisclosure: false  # 쿠팡 파트너스 링크가 있으면 true → 글 첫머리에 대가성 문구 자동 삽입
---
