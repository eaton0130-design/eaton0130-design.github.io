---
title: "default"
date: 2026-11-16T09:11:11+08:00
draft: false
tags: []
---

\---

date: '{{ .Date }}'

draft: false

title: {{ replace .File.ContentBaseName "-" " " | title }}

\---

