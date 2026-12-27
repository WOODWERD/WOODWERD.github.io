#!/usr/bin/env python3
"""Writes the All WOODWERD tools menu into a tool's pages: python3 tools/menu.py <tool key> <page.html> ...
For ctrl-docs-theme, whose one template serves five sites: python3 tools/menu.py docs overrides/main.html"""
import re, sys
from build import menu, tools

DOCS = ("corsair-ctrl", "cyd-case", "cyd-flow-ctrl", "cyd-media-ctrl", "cyd-claude-ctrl")

def docs_menu():
    """Each docs site marks itself when it is built, by its repo_name."""
    plain = menu().split("\n")
    for i, line in enumerate(plain):
        for key in DOCS:
            here = next(l for l in menu(key).split("\n") if 'class="here"' in l)
            mine = re.search(r'<li class="here".*?</li>', here)[0]
            other = re.search(rf'<li><a href="[^"]*/{key}/">.*?</li>', line)
            if other:
                line = line.replace(other[0], f'{{% if config.repo_name == "{key}" %}}{mine}{{% else %}}{other[0]}{{% endif %}}')
        plain[i] = line
    return "\n".join(plain)

key, pages = sys.argv[1], sys.argv[2:]
assert key == "docs" or key in tools, f"{key} is not in tools.json"
for path in pages:
    text = open(path, encoding="utf8").read()
    block = docs_menu() if key == "docs" else menu(key)
    new, n = re.subn(r'(<details\b[^>]*\b(?:alltools|kitmenu)\b.*?</summary>\s*)<div class="(?:toolmenu|kitpanel)[^>]*>.*?</div>(\s*</details>)', lambda m: m[1] + block + m[2], text, flags=re.S)
    print(f"{path}: {'written' if n == 1 else f'NOT WRITTEN, {n} menus found'}")
    if n == 1:
        open(path, "w", encoding="utf8").write(new)
