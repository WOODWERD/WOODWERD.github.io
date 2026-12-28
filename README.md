# WOODWERD Toolkit

Every WOODWERD tool, sorted by what you want to do, and the how-tos they share, at [woodwerd.github.io](https://woodwerd.github.io/).

- [Photo to Gridfinity bin](https://woodwerd.github.io/photo-to-gridfinity-bin.html): a bin shaped to your tool, from a photo, with no CAD. Uses Trace Ctrl and Grid Ctrl.
- [Set up GitHub](https://woodwerd.github.io/github.html): one private repo and one fine-grained token for the tools that sync.

Each tool keeps its own user guide on its own site. A guide belongs here only when more than one tool needs it, and it stays generic: what a single tool writes or where its buttons are goes in that tool's guide.

## Working on it

The pages are plain files that GitHub Pages publishes from `main` as they are. The strip, theme switch and footer are shared, so edit `tools/*.html` and run:

```
python3 tools/build.py
```

The tools are listed once, in `tools/tools.json`. It feeds the front page and the All WOODWERD tools menu. The build also writes `sitemap.xml` and `robots.txt` from it, for every tool's site: `pages` adds pages beyond the first, and `sitemap` points to a site's own. After changing it, run the build, then write the menu into each tool's pages:

```
python3 tools/menu.py box-ctrl ../box-ctrl/site/index.html ../box-ctrl/site/guide.html
python3 tools/menu.py docs ../ctrl-docs-theme/overrides/main.html
```

Serve locally with `python3 -m http.server 8151`. Every committed version adds an entry to [CHANGELOG.md](CHANGELOG.md).

MIT licence. Inter and JetBrains Mono are bundled under the SIL Open Font License, in `fonts/`.
