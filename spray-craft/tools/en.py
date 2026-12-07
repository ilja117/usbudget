#!/usr/bin/env python3
"""Будує англійську версію сайту в en/ з українських сторінок і словника tools/en_strings.py.
Запуск (після gen.py):  python3 tools/en.py
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from en_strings import EN

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "en"
CYR = re.compile("[А-Яа-яІіЇїЄєҐґ]")
ATTRS = "alt|placeholder|aria-label|title|content|data-info|data-service|value"
missing = set()

def tr(text):
    core = " ".join(text.split())
    if not core or not CYR.search(core):
        return text
    if core not in EN:
        missing.add(core); return text
    lead = text[:len(text) - len(text.lstrip())]; trail = text[len(text.rstrip()):]
    return lead + EN[core] + trail

def translate(s):
    parts = re.split(r"(?s)(<script.*?</script>|<style.*?</style>)", s)
    for i in range(0, len(parts), 2):
        p = parts[i]
        p = re.sub(r">([^<]+)<", lambda m: ">" + tr(m.group(1)) + "<", p)
        p = re.sub(rf'\b({ATTRS})="([^"]*)"', lambda m: f'{m.group(1)}="{tr(m.group(2))}"', p)
        parts[i] = p
    return "".join(parts)

def main():
    OUT.mkdir(exist_ok=True)
    for page in sorted(ROOT.glob("*.html")):
        s = page.read_text(encoding="utf-8")
        s = s.replace('<html lang="uk">', '<html lang="en">')
        s = translate(s)
        s = re.sub(r'(href|src)="(css|js|img)/', r'\1="../\2/', s)
        s = s.replace('class="lang-sw" href="en/', 'class="lang-sw" href="../').replace('lang="en" title="English">EN<', 'lang="uk" title="Українська">UA<')
        s = s.replace(">6–8 $<", ">$6–8<")
        s = s.replace(f"<b>UA</b> · <a href="en/{page.name}">EN</a>', f'<a href="../{page.name}">UA</a> · <b>EN</b>')
        (OUT / page.name).write_text(s, encoding="utf-8")
    print("en/: %d pages" % len(list(OUT.glob("*.html"))))
    for m in sorted(missing): print("NO TRANSLATION:", m)

if __name__ == "__main__":
    main()
