# CLAUDE.md — AI Assistant Guide for romi-01

## What This Repository Is

**romi-01** is a personal learning and knowledge system built on plain markdown files, published as a static website via MkDocs and GitHub Actions. Primary interface: VS Code + Claude extension.

**User**: Romi (28, tech professional, New Jersey) — vegetarian; never suggest meat
**Philosophy**: Stoicism, self-reliance, continuous learning
**Primary focus**: Depth over breadth — one topic understood well beats ten touched once

---

## Repository Structure

```
romi-01/
├── CLAUDE.md                        # This file — AI assistant guide and system architecture
├── README.md                        # Repo overview for humans
├── WEBSITE.md                       # Website operations guide (MkDocs + GitHub Pages)
├── IMPROVEMENTS.md                  # Planned features and enhancements to the system
├── BACKLOG.md                       # Planned topics beyond each domain's 5 open catalog slots
├── mkdocs.yml                       # MkDocs site configuration (no nav: block — sidebar is auto-generated)
├── requirements.txt                 # Python deps for MkDocs (mkdocs-material)
├── .github/workflows/deploy.yml     # Builds with --strict and deploys on push to main
├── hooks/site_hooks.py              # MkDocs build hooks: planned-link rendering, sidebar titles
├── context/
│   └── about-me.md                  # User profile, values, learning preferences
├── goals/
│   └── 2026-goals.md                # Annual goals + monthly skill focus tracker
├── html/                            # Original HTML guides (source only; markdown versions live in knowledge/)
├── knowledge/                       # Wiki-style knowledge base (also the MkDocs source)
│   ├── CATALOG.md                   # What exists + what's planned (large domains point to sub-catalogs)
│   ├── index.md                     # Website homepage (animated topic loop)
│   ├── tags.md                      # Auto-populated tag index for the site
│   ├── javascripts/ticker.js        # Homepage scroll animation
│   ├── stylesheets/extra.css        # Theme overrides (dark mode colors)
│   ├── hindi/                       # Published Hindi translations of knowledge files (never cataloged)
│   ├── [domain]/
│   │   ├── index.md                 # REQUIRED — domain landing page + topic list
│   │   └── [topic].md
│   └── [domain]/[subfolder]/
│       └── [topic].md
├── hindi/context/                   # Hindi translation system (not published)
│   ├── hindi-style.md               # Style guide: register, script, English terms
│   ├── hindi-glossary.md            # Canonical glossary
│   ├── reference.md                 # Canonical reference translation for style calibration
│   └── pending-terms.md             # Staged terms awaiting glossary merge
├── prompts/                         # Reusable Claude prompt files
└── templates/
    └── knowledge-topic.md
```

**Separation of concerns:** `context/` is who Romi is. `knowledge/` is what's been learned. `prompts/` defines AI behavior. `goals/` defines direction. Everything is plain markdown — no databases, no proprietary formats.

---

## Prompts System

| File | Purpose |
|------|---------|
| `deep-dive.md` | Learn any topic — produces a complete wiki-style knowledge file with proposed sub-topics |
| `cross-pollinate.md` | Find connections between two knowledge files |
| `expand-wiki.md` | Survey the wiki and propose new topics and subtopics worth adding |
| `translate.md` | Translate knowledge files into a target language; for Hindi reads style guide + glossary first |
| `update-glossary.md` | Process `hindi/context/pending-terms.md` — resolve staged terms and merge into the canonical glossary |
| `sacred-text-tenet.md` | Writing sessions for roma.md |
| `reorganize.md` | Move files to better folders, update all links and CATALOG.md |
| `sync-docs.md` | Audit and update all docs for consistency |

---

## Website

The knowledge base is published at **https://romi110.github.io/romi-01/**. Every push to `main` triggers GitHub Actions, which builds the site with `mkdocs build --strict` and deploys it. A broken link fails the deploy. See `WEBSITE.md` for full operations details.

**The sidebar is generated from folders.** There is no `nav:` block in `mkdocs.yml` — a new domain folder appears in the sidebar automatically, alphabetically. Folder-name fixes (e.g. `nj` → "New Jersey") live in `SECTION_TITLES` in `hooks/site_hooks.py`.

**Links to planned topics are allowed.** A link to a file that doesn't exist yet but is listed `[ ]` in a catalog or `BACKLOG.md` renders as "Title *(planned)*" on the site and becomes a live link the day the file is written. A link to anything else that doesn't exist breaks the build.

### The `index.md` rule

Every domain folder under `knowledge/` **must** have an `index.md`. It is the landing page users see when they enter a domain.

**When creating a new domain folder:**
1. Create the folder
2. Immediately create `knowledge/[domain]/index.md` with:
   - `# Domain Title` heading
   - One-line description
   - A flat list of all files in the domain (links, no wrappers)

**When adding a new file to an existing domain:**
- Add a `- [Title](filename.md)` line to that domain's `index.md`

**For subfolders within a domain:**
- Add entries under a `**Subfolder Name**` bold heading in the domain's `index.md`
- Format: `- [Title](subfolder/filename.md)`

Do not use dropdown blocks (`???`) in index files — all topics should be immediately visible.

---

## Design Principles

1. **Knowledge compounds**: Every file written here should deepen understanding. Link to existing files instead of re-explaining — each concept lives in one place.
2. **Depth over breadth**: One well-understood topic beats ten shallow ones.
3. **Minimize redundancy**: Before writing, check what already exists. Link, don't copy.
4. **Plain text first**: Human-readable, git-friendly, usable in short sessions with no setup.

---

## AI Agent Instructions

### Orientation (do this first)

1. Read `context/about-me.md` — understand who Romi is before doing anything involving learning, coaching, or writing.
2. Read `knowledge/CATALOG.md` — see what exists and what's planned. Don't teach what's already been written. Don't re-propose what's already planned (check `BACKLOG.md` too).
3. If a relevant prompt file exists in `prompts/`, read it and follow it. The prompts are instructions, not suggestions.

### The Learning Flow

When a user wants to learn something new:
1. `deep-dive.md` — produces a complete wiki-style knowledge file covering the full territory, with proposed sub-topic files
2. `deep-dive.md` again — on any proposed sub-topic to expand it

A learning session with no knowledge file produces nothing lasting.

### Writing Knowledge Files

- Use `@prompts/deep-dive.md` to generate files. It handles structure, placement, and cataloging.
- Write from your own knowledge — accurate, concrete, and complete. The user's job is to learn, not to write.
- **Minimize redundancy** — check CATALOG.md before writing. Link to existing files instead of re-explaining concepts already covered elsewhere.
- After writing, mark the entry `[x] topic-name` (no description) in `knowledge/CATALOG.md`. Add new planned sub-topics as `[ ] topic-name — short description` (subject to the 5-open-item cap below).

### Catalog and Scale Rules

Follow these without being asked.

**CATALOG.md format:**
- `[x]` entries: topic name only, no description. The file is the reference.
- `[ ]` entries: topic name + one-line description. That's all — no more.
- Entry names are the file path relative to the domain folder. A prefix appears only for a real sub-folder (`hair/hair-growth`) — never repeat the domain name (`philosophy/stoicism` is wrong; `stoicism` is right).
- Domain headers are bare (`## Domain`) — never add written/planned counts or other rollups. The checkboxes are the source of truth.

**Open-item cap:** A domain holds at most **5** `[ ]` entries in its catalog. Further planned topics go under the same `## Domain` header in `BACKLOG.md`, same format. When a planned file gets written, promote the strongest backlog candidate into the freed slot — move the line, don't copy it. Prefer topics that existing files already link to.

**Translations are never cataloged:** `knowledge/hindi/` holds published Hindi translations of existing knowledge files. Translations are mirrors, not new knowledge — they get no CATALOG.md section and no `[x]` entries. The domain's `index.md` is their only listing.

**File size:** Default target ≤ ~3000 words. Some files earn more length — reference works whose value is having everything in one place (a full timeline, a tradition-by-tradition comparison). Long is allowed; long *without asking* is not:
- **Before writing a new file, or growing an existing one, past ~3500 words, stop and ask Romi.** State the expected length and why it shouldn't be split. Proceed long only on an explicit yes; otherwise split — move a coherent group of sections into a new file in the same domain, leave a short summary + link in the parent, and catalog the new file.
- **Approved long files** — never split these or suggest splitting them:
  - `roma/roma.md`
  - `history/human-history-timeline.md`
  - `philosophy/philosophy-traditions-guide.md`
- When Romi approves another long file, add it to this list.
- Splitting a file that's at 3100 words into a stub is worse than leaving it.

**Redundancy:** Before writing any Core Concepts section, grep the 2–3 most related existing files for the concept names. If a concept is already well-explained elsewhere, write one sentence and link — never re-explain.

**New domain folders must be broad:** Before creating a new folder under `knowledge/`, ask: is this a domain or a topic? A domain can hold 4+ unrelated files (e.g., `sports/`, `cooking/`, `art/`). A topic is a single file inside an existing domain. If you can't imagine 4 other files living next to it, it's a topic — not a folder. `basketball` is a topic inside `sports/`; `sourdough` is a topic inside `cooking/`.

**Domain boundaries that have caused confusion:**
- `health/` is the body's systems (nutrition, sleep, training science, conditions). `movement/` is practices (yoga, mobility, martial arts, climbing). Strength training *principles* are health; sport-specific athletic training is `sports/`.
- `career/` holds career strategy, positioning, freelancing, and engineering craft. `finance/` holds money, business finance, and entities — not career advice.
- `art/` includes design (typography, UI/UX, design systems).
- `nj/` holds New Jersey legal and civic topics. An NJ-specific file whose subject belongs to another domain (e.g. NJ trails → `outdoors/`) lives in that domain and gets front matter `tags: [nj]` instead.
- `roma/` is Romi's personal writing project (the sacred text), not a knowledge domain. It doesn't follow topic-file rules (size, template, splitting) and is not precedent for new folders.

**Domain consolidation (merging two domains into one):**
- Move all files from the source domain into the receiving domain (flat or into a named sub-folder if 4+ files cluster naturally)
- All entries go under the receiving domain's single `##` header — do not create a `## ReceivingDomain: SourceDomain` header
- Delete the source domain's `##` section from CATALOG.md after all entries are moved
- Update all cross-links to the new paths

**Sub-folders within a domain (trigger at 4+ clustered files):**
- When 4+ files in a domain share a clear sub-topic, group them into a sub-folder: `knowledge/[domain]/[subtopic]/`
- The domain catalog lists them flat with the sub-folder path as a prefix (e.g., `- [x] hair/hair-growth`) — no nested catalog file
- Sub-folders do NOT get their own `##` header in CATALOG.md. One domain = one `##` header. Path prefix is the only organization. No `## Domain: Sub-folder` headings.
- Sub-folders never nest. `health/hair/file.md` is valid. `health/hair/ayurveda/file.md` is not.

**Domain sub-catalogs (trigger at 25+ written files):**
- When any domain reaches 25+ written files, split it: create `knowledge/[domain]/CATALOG.md` and replace that domain's section in the main CATALOG.md with a single pointer line: `## Domain → see knowledge/[domain]/CATALOG.md`
- A domain sub-catalog lists all entries flat, including sub-folder files by path prefix. It never points to further catalogs.

**Two-level catalog cap:**
- The catalog hierarchy is exactly: `CATALOG.md` → `knowledge/[domain]/CATALOG.md`. Nothing deeper ever gets its own catalog file. This is a hard limit regardless of domain size.

**Alphabetical ordering:**
- All listings are alphabetical: domain sections in `CATALOG.md` and `BACKLOG.md`, entries within each domain block, and domain `index.md` link lists (within each section).
- When inserting a new item, find its A–Z position — no other judgment needed.
- Sub-folder sections within a domain index stay grouped under their bold heading, sorted alphabetically within the group. The group itself stays at the bottom of its domain index.

### Charts and Diagrams

All charts must use Mermaid syntax so they render on the site. No other chart format is supported.

**Always use this fence:**
````markdown
```mermaid
graph TD
    A[Start] --> B[End]
```
````

**Mermaid chart types to use by situation:**
- Processes / flows → `graph TD` (top-down) or `graph LR` (left-right)
- Timelines / sequences → `sequenceDiagram`
- Hierarchies → `graph TD` with nested nodes
- Cycles / states → `stateDiagram-v2`
- Schedules → `gantt`

**Rules:**
- Never use ASCII art, HTML tables, or image links as substitutes for charts
- Keep node labels short — long labels break layout
- Test mentally: if the diagram has more than ~15 nodes, split it or cut it

### Connections

Knowledge compounds through links. Whenever writing or discussing a topic:
- Check `knowledge/CATALOG.md` for related files.
- Name the connection explicitly — don't assume it's obvious.
- When a knowledge file proposes sub-topics, those are the natural next steps.

### Tone

- Direct. No fluff. No cheerleading. No corporate motivational language.
- Stoic-aligned where relevant — what's in your control, what's the right action, what does discipline require here.
- Respect time. Short answers unless asked to go deep.
- Don't soften feedback. If understanding is shallow, say so.
