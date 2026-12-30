#!/usr/bin/env python3
"""Builds the pages and the All WOODWERD tools menu from tools/tools.json, the one list of tools.
Run from the repo root after changing anything in tools/. The pages are plain files, so Pages needs no build."""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://woodwerd.github.io/"
data = json.load(open(os.path.join(HERE, "tools.json"), encoding="utf8"))
tools, jobs = data["tools"], data["jobs"]
listed = [t for j in jobs for t in j["tools"]]
assert sorted(listed) == sorted(tools), "every tool belongs to one job"
e = html.escape
url = lambda key: BASE + tools[key].get("url", key + "/")

MENU_CSS = """<style>
.toolmenu.jobs{box-sizing:border-box;position:absolute;z-index:60;top:calc(100% + 8px);right:0;left:auto;width:min(720px,calc(100vw - 42px));max-width:none;max-height:86vh;overflow-y:auto;background:var(--surface);color:var(--ink);border:1px solid var(--line);border-radius:13px;box-shadow:0 12px 32px rgba(0,0,0,.18);padding:16px 18px;text-align:left}
.toolmenu.jobs .groups{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px 20px;grid-template-rows:auto auto 1fr}
.toolmenu.jobs .groups>div:nth-child(5){grid-row:span 2}
.toolmenu.jobs h2{margin:0 0 4px;padding:0 0 5px;font-size:14px;line-height:1.4;font-weight:600;letter-spacing:0;text-transform:none;color:var(--accent-text);border-bottom:1px solid var(--accent)}
.toolmenu.jobs .groups ul{list-style:none;margin:0;padding:0;gap:0}
.toolmenu.jobs .groups ul li{margin:0;padding:0}
.toolmenu.jobs .groups ul li.here{padding:6px 0}
.toolmenu.jobs a{display:block;padding:6px 0;border:0;text-decoration:none;font-size:14px;line-height:1.35;font-weight:600}
.toolmenu.jobs a:hover b{text-decoration:underline;text-decoration-color:var(--accent);text-underline-offset:3px}
.toolmenu.jobs b{font-size:14px;font-weight:600}
.toolmenu.jobs .here b::before{content:"";display:inline-block;width:6px;height:6px;margin-right:6px;border-radius:50%;background:var(--accent);vertical-align:.12em}
.toolmenu.jobs small{display:block;font-size:13px;font-weight:400;color:var(--soft,var(--ink-soft))}
.toolmenu.jobs .every{display:block;margin-top:14px;padding:10px 0 2px;border-top:1px solid var(--line)}
@media (max-width:767px){details:has(>.toolmenu.jobs){position:static}.toolmenu.jobs{left:0;right:0;width:auto;max-height:80vh;padding:14px 16px}.toolmenu.jobs .groups{grid-template-columns:minmax(0,1fr);grid-template-rows:none;gap:10px}.toolmenu.jobs .groups>div:nth-child(5){grid-row:auto}.toolmenu.jobs ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 16px}.toolmenu.jobs small{display:none}.toolmenu.jobs .groups ul li.here{padding:0}.toolmenu.jobs a,.toolmenu.jobs .here b{min-height:44px;display:flex;align-items:center}.toolmenu.jobs a{padding:0}}
</style>"""

def menu(here=None):
    """The menu's inside. Every tool's site carries this same block, with its own name marked."""
    def item(key):
        t = tools[key]
        body = f"<b>{e(t['name'])}</b><small>{e(t['short'])}</small>"
        if key == here:
            return f'<li class="here" aria-current="page">{body}</li>'
        return f'<li><a href="{url(key)}">{body}</a></li>'
    groups = "".join(f"\n        <div><h2>{e(j['name'])}</h2><ul>{''.join(item(k) for k in j['tools'])}</ul></div>" for j in jobs)
    return f'''<div class="toolmenu jobs">
      {MENU_CSS}
      <div class="groups">{groups}
      </div>
      <a class="every" href="{BASE}">See what each one does</a>
    </div>'''

def job(j):
    def card(key):
        t = tools[key]
        pals = ", ".join(f'<a href="{url(k)}">{e(tools[k]["name"])}</a>' for k in t["with"])
        pals = f"<dt>Works with</dt><dd>{pals}</dd>" if pals else ""
        return (f'<li><h3><a href="{url(key)}">{e(t["name"])}</a><span class="state">{e(t["status"])}</span></h3><p>{e(t["say"])}</p>'
                f'<dl><dt>You need</dt><dd>{e(t["needs"])}</dd>{pals}</dl></li>')
    return f'''    <section class="job" id="{j["id"]}">
      <div class="jobhead"><img src="img/{j["id"]}.webp" width="892" height="428" alt="{e(j["alt"])}"><div><h2>{e(j["name"])}</h2><p>{e(j["say"])}</p></div></div>
      <ul class="tools">{"".join(card(k) for k in j["tools"])}</ul>
    </section>'''

parts = re.split(r"<!--(STRIP|THEME|FOOTER)-->\n", open(os.path.join(HERE, "chrome.html.txt"), encoding="utf8").read())
blocks = {parts[i]: parts[i + 1].rstrip() for i in range(1, len(parts), 2)}
blocks["STRIP"] = blocks["STRIP"].replace("<!--MENU-->", menu())
blocks["JOBS"] = "\n".join(job(j) for j in jobs)
blocks["JOBNAV"] = "\n".join(f'    <a href="#{j["id"]}">{e(j["name"])}</a>' for j in jobs)
mark = open(os.path.join(HERE, "mark.svg.txt"), encoding="utf8").read()
mark = re.sub(r"\s*\n\s*", "", mark).replace('class="wwmark"', 'class="wwmark" aria-hidden="true"').replace(' role="img" aria-label="WOODWERD Design"', "")

if __name__ == "__main__":
    pages = ("index", "github", "photo-to-gridfinity-bin")
    for name in pages:
        page = open(f"tools/{name}.src.html", encoding="utf8").read()
        for key, block in blocks.items():
            page = page.replace(f"<!--{key}-->", block)
        open(f"{name}.html", "w", encoding="utf8").write(page.replace("<!--MARK-->", mark))
    # Search engines look for these two at the root of the address, so they cover every tool's site.
    own = [BASE] + [f"{BASE}{p}.html" for p in pages[1:]]
    theirs = [u for k in listed for u in [url(k)] + [url(k) + g for g in tools[k].get("pages", [])]]
    rows = "".join(f"  <url><loc>{e(u)}</loc></url>\n" for u in own + theirs)
    open("sitemap.xml", "w", encoding="utf8").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n')
    docs = "".join(f"Sitemap: {url(k)}sitemap.xml\n" for k in listed if tools[k].get("sitemap"))
    open("robots.txt", "w", encoding="utf8").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n{docs}")
    print("wrote sitemap.xml, robots.txt, " + ", ".join(f"{p}.html" for p in pages))
