#!/usr/bin/env python3
"""연도 폴더(예: 2026/)에서 가장 최근 주보(YYYY-MM-DD.html)를 찾아 index.html을 갱신한다."""
import html
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
pattern = re.compile(r"^(\d{4})-(\d{2})-(\d{2})\.html$")

latest = None
for f in root.glob("[0-9][0-9][0-9][0-9]/*.html"):
    if pattern.match(f.name) and (latest is None or f.name > latest.name):
        latest = f
if latest is None:
    raise SystemExit("주보 파일을 찾지 못했습니다.")

def og(prop, text):
    m = re.search(r'<meta\s+property="og:%s"\s+content="([^"]*)"' % prop, text)
    return m.group(1) if m else ""

text = latest.read_text(encoding="utf-8")
rel = f"./{latest.parent.name}/{latest.name}"
title = og("title", text) or "한샘교회 주일주보"
desc = og("description", text)

out = f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta http-equiv="refresh" content="0; url={rel}" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>한샘교회 모바일 주보</title>
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:type" content="website" />
</head>
<body>
  <p>최신 주보로 이동 중입니다. <a href="{rel}">여기를 눌러 바로 보기</a></p>
</body>
</html>
"""
(root / "index.html").write_text(out, encoding="utf-8")
print("latest:", rel)
