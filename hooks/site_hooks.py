"""MkDocs build hooks for romi-01 (registered under `hooks:` in mkdocs.yml).

1. Planned links: a link to a knowledge file that doesn't exist yet, but is
   listed as `[ ]` in a CATALOG.md or BACKLOG.md, renders as plain text marked
   "(planned)". The source keeps the real link, so it starts working the day the
   file is written. Any other missing target is left alone for MkDocs to report,
   which fails the build under --strict.
2. Nav: folder-generated sections get proper titles, CATALOG pages stay out of
   the sidebar, and Tags sits right after Home.
"""
import glob
import os
import posixpath
import re

PLANNED_ENTRY = re.compile(r"^\s*- \[ \] (\S+)")
MD_LINK = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s#]+\.md)(#[^)\s]*)?\)")
SECTION_TITLES = {"Nj": "New Jersey", "Ai": "AI"}

_planned = set()
_docs = set()


def on_config(config):
    root = os.path.dirname(config.config_file_path)
    sources = glob.glob(os.path.join(config.docs_dir, "**", "CATALOG.md"), recursive=True)
    sources.append(os.path.join(root, "BACKLOG.md"))
    _planned.clear()
    for path in sources:
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                m = PLANNED_ENTRY.match(line)
                if m:
                    _planned.add(posixpath.basename(m.group(1)).lower())
    return config


def on_files(files, config):
    _docs.clear()
    _docs.update(f.src_uri for f in files.documentation_pages())
    return files


def on_page_markdown(markdown, page, config, files):
    base = posixpath.dirname(page.file.src_uri)

    def replace(m):
        text, target = m.group(1), m.group(2)
        if re.match(r"^[a-z]+:", target):
            return m.group(0)
        if posixpath.normpath(posixpath.join(base, target)) in _docs:
            return m.group(0)
        if posixpath.basename(target)[:-3].lower() in _planned:
            return f"{text} *(planned)*"
        return m.group(0)

    return MD_LINK.sub(replace, markdown)


def on_nav(nav, config, files):
    def walk(items):
        kept = []
        for item in items:
            if item.is_page and item.file and item.file.src_uri.endswith("CATALOG.md"):
                continue
            if item.is_section:
                item.title = SECTION_TITLES.get(item.title, item.title)
                item.children = walk(item.children)
            kept.append(item)
        return kept

    nav.items = walk(nav.items)
    tags = next((i for i in nav.items if i.is_page and i.file and i.file.src_uri == "tags.md"), None)
    if tags:
        nav.items.remove(tags)
        nav.items.insert(1, tags)

    # Rebuild page order and footer prev/next links to match the edited sidebar.
    def pages(items):
        for item in items:
            if item.is_page:
                yield item
            elif item.is_section:
                yield from pages(item.children)

    nav.pages = list(pages(nav.items))
    for i, page in enumerate(nav.pages):
        page.previous_page = nav.pages[i - 1] if i > 0 else None
        page.next_page = nav.pages[i + 1] if i + 1 < len(nav.pages) else None
    for page in files.documentation_pages():
        if page.src_uri.endswith("CATALOG.md") and page.page:
            page.page.previous_page = page.page.next_page = None
    return nav
