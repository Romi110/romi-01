# Prompt: Sync Docs

## Purpose
Audit the entire repo for drift. Check that documentation reflects the actual state of files, prompts, and knowledge. Fix what's stale. Flag what's missing.

## When to Use
- After structural changes (adding/removing files, rewriting prompts)
- Monthly maintenance

## What to Audit

Work through each check in order. Report findings before making changes.

---

### 1. File Inventory
List every file currently in the repo. Compare against:
- The prompts table in `CLAUDE.md`
- The prompts table in `prompts/README.md`
- The catalog in `knowledge/CATALOG.md` (plus domain sub-catalogs) — this is the authoritative file registry

Flag anything that exists in docs but not on disk, or on disk but not in docs.

---

### 2. Prompts Check
For each prompt listed in `prompts/README.md`:
- Does the file exist?
- Does the description match what the prompt actually does?
- Is it referenced correctly in `CLAUDE.md`?

---

### 3. Knowledge Index Check
For each file in `knowledge/`:
- Is it listed in `knowledge/CATALOG.md` under the correct category?
- Note: `[x]` entries have no descriptions by design. Only `[ ]` planned entries carry descriptions.

---

### 4. Learning Topics Check
Read `knowledge/CATALOG.md`. For each topic marked `[ ]` (planned):
- Does a knowledge file already exist for it? If so, mark it `[x]`.

For each topic marked `[x]` (done):
- Does the referenced knowledge file actually exist on disk?

Also check: no domain has more than 5 `[ ]` entries (overflow belongs in `BACKLOG.md`), and nothing in `BACKLOG.md` already has a file.

---

### 5. Site Build Check
Run `python -m mkdocs build --strict`. It must finish with no warnings. Any broken-link warning is a real error — links to planned topics are already handled by `hooks/site_hooks.py`.

---

## Output Format

Report findings in this structure:

```
## Sync Report — [date]

### Found Issues
- [file]: [what's wrong]
- ...

### Proposed Fixes
- [what to change and where]
- ...

### Already in Sync
- [areas that are clean]
```

Then ask: "Fix all of these, fix specific ones, or review first?"

Do not make changes without confirmation unless the user explicitly says to fix everything.

## After Syncing
Verify `knowledge/CATALOG.md` matches the actual state of all files on disk.
