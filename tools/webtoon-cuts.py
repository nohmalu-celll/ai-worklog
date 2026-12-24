#!/usr/bin/env python3
"""웹툰 컷(PNG)을 블로그용 JPG로 바꾼다. AI 생성 표시(XMP 메타데이터)는 그대로 옮긴다.

사용: python3 tools/webtoon-cuts.py <컷 PNG 폴더> <내보낼 폴더> [가로폭=1280] [품질=84]
  - 폴더 안의 PNG를 이름순으로 cut01.jpg, cut02.jpg … 로 저장한다.
  - 내보낸 폴더를 static/images/webtoon/<이름>/ 에 넣고(또는 관리자 화면에서 올리고),
    글 머리말 cutDir 에 /images/webtoon/<이름> 을 적는다.
메타(XMP)가 없는 PNG가 있으면 경고한다. 지워진 것이 아닌지 원본을 확인할 것.
"""
import sys, pathlib
from PIL import Image

src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
width = int(sys.argv[3]) if len(sys.argv) > 3 else 1280
quality = int(sys.argv[4]) if len(sys.argv) > 4 else 84
dst.mkdir(parents=True, exist_ok=True)
files = sorted(p for p in src.iterdir() if p.suffix.lower() == ".png")
for i, f in enumerate(files, 1):
    im = Image.open(f)
    xmp = im.info.get("xmp") or im.info.get("XML:com.adobe.xmp")
    if isinstance(xmp, str):
        xmp = xmp.encode("utf-8")
    im = im.convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    out = dst / f"cut{i:02d}.jpg"
    kw = {"quality": quality, "optimize": True, "progressive": True}
    if xmp:
        kw["xmp"] = xmp
    else:
        print(f"경고: {f.name} 에 AI 생성 표시(XMP)가 없습니다", file=sys.stderr)
    im.save(out, **kw)
    check = Image.open(out).info.get("xmp")
    print(f"{f.name} -> {out.name} {im.width}x{im.height} {out.stat().st_size//1024}KB XMP={'있음' if check else '없음'}")
