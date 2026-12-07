#!/usr/bin/env python3
"""Збирає автономні копії сторінок у preview/: CSS, JS і зображення вбудовані у файл,
тож сторінку можна відкрити окремо (пошта, месенджер, попередній перегляд) і фото будуть на місці.
Для розміщення на хостингу використовуйте звичайні файли з кореня, а не preview/.
Запуск:  python3 tools/preview.py
"""
import base64, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "preview"
MIME = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".svg": "image/svg+xml"}
_cache = {}

def data_uri(rel):
    if rel not in _cache:
        f = ROOT / rel
        _cache[rel] = f"data:{MIME[f.suffix]};base64," + base64.b64encode(f.read_bytes()).decode()
    return _cache[rel]

def inline_imgs(text):
    text = re.sub(r'(src|href)="(img/[^"]+)"', lambda m: f'{m.group(1)}="{data_uri(m.group(2))}"', text)
    return re.sub(r'url\((?:\.\./)?(img/[^)]+)\)', lambda m: f"url({data_uri(m.group(1))})", text)

def main():
    OUT.mkdir(exist_ok=True)
    css = inline_imgs((ROOT / "css/site.css").read_text(encoding="utf-8"))
    (OUT / "en").mkdir(exist_ok=True)
    for page in sorted(ROOT.glob("*.html")) + sorted(ROOT.glob("en/*.html")):
        s = page.read_text(encoding="utf-8").replace('"../css/', '"css/').replace('"../js/', '"js/').replace('"../img/', '"img/')
        s = s.replace('<link rel="stylesheet" href="css/site.css">', "<style>\n" + css + "</style>")
        s = re.sub(r'<script src="(js/[^"]+)"></script>',
                   lambda m: "<script>\n" + (ROOT / m.group(1)).read_text(encoding="utf-8") + "</script>", s)
        s = inline_imgs(s)
        out = OUT / page.relative_to(ROOT)
        out.write_text(s, encoding="utf-8")
        print(f"preview/{out.relative_to(OUT)}: {len(s) // 1024} KB")

if __name__ == "__main__":
    main()
