---
name: repo-explainer
description: Build or update an interactive one-page visual explainer of a code repository, with a transit-style map of its flows, step-by-step journeys with failure scenarios, and a plain-language script for explaining it to others. Use when asked to visualize or map how a repo works, onboard someone to a codebase, build a repo explainer, or refresh an existing one after the code changed.
---

# Repo explainer

One self-contained HTML page that teaches how a repo works, so the reader can understand it and
explain it to someone else. Every claim on it cites a file.

Files in this skill's folder:

- `template.html` is the finished page with no content. All content goes in its
  `<script type="application/json" id="explainer-data">` block. Don't edit the rest.
- `check.py` validates that block against the repo and reports **drift**. Run it from inside the repo
  being explained: `python3 <this folder>/check.py <page.html>`. It needs git and Python 3.9+.

| View | Shows |
| --- | --- |
| **Map** | Every flow as a coloured line, with components as stations and interchanges where flows meet. |
| **Journeys** | One flow at a time, step by step, with a scenario switcher that shows where each failure stops. |
| **Explain it** | The pitch, every journey's "say" lines in order, and one line per folder. Built from the same data. |

## Data

```json
{
  "meta": { "title": "Acme API", "commit": "<short sha>", "updated": "YYYY-MM-DD", "pitch": "Three sentences, max." },
  "lines": [{ "id": "request", "name": "Request", "color": 1, "stations": ["client", "auth", "orders"] }],
  "stations": [{ "id": "auth", "name": "Auth", "summary": "…", "source": ["src/auth.ts"] }],
  "journeys": [{
    "id": "create-order", "line": "request", "name": "Create an order", "result": "201 Created",
    "steps": [{ "station": "auth", "title": "…", "body": "…", "code": "…", "say": "…", "source": ["src/auth.ts"] }],
    "scenarios": [{ "id": "no-token", "label": "No token → 401", "stopAt": "auth", "result": "401 Unauthorized",
                    "step": { "title": "…", "body": "…", "code": "…", "say": "…" } }]
  }],
  "folders": [{ "path": "src", "about": "…" }]
}
```

- Ids are kebab-case. `color` is 1 to 5.
- A line lists its stations in order of travel. It may share **one** station with earlier lines, as
  its first stop (a branch) or its last (a merge).
- Every line needs at least one journey. Use `"scenarios": []` when there are none.
- `optional` on a station or scenario names the flag or setting that turns it on, and the page
  draws it dashed. Leave it out otherwise.
- `"success": true` on a scenario marks a different outcome that isn't a failure.
- `folders` covers every tracked top-level folder except dot-folders.
- Write `<` as `\u003c` inside the JSON, so a snippet can't close the script block.

## Facts

The text says only what the cited files show. Use docs for the *why*; when they disagree with the
code, the code wins. Snippets are short excerpts of real code, trimmed with `…`. Never copy a secret
or real personal data into one. Numbers appear only when a command produced them. Write "say" lines
in plain language for someone who has never opened the repo.

## Build

1. Read the entry points, routing, data stores and background work. Pick the 2 to 5 flows that
   explain the most. Aim for 4 to 8 stations each.
2. Ask where to save the page if the user hasn't said. Default: `docs/repo-explainer.html`.
3. Copy `template.html` there and fill in the data block. Follow the real order of execution, and
   give the main journey its real failure cases.
4. Set `meta.commit` to `git rev-parse --short HEAD`. If you described uncommitted code, tell the
   user, because drift is measured from that commit.
5. Run `check.py` until it prints `OK`.
6. Open the page in a browser. Check that station labels don't overlap, and walk each journey and
   scenario.

## Update

1. Run `check.py`. Its drift lines name cited files that changed since `meta.commit`, and folders
   the page doesn't describe.
2. Reread each of those files and correct the entries that cite it. Then look through
   `git diff --stat <meta.commit>..HEAD` for new flows or components that nothing cites yet.
3. Set `meta.commit` and `meta.updated` only after that review, then repeat build steps 5 and 6.

## Sharing

The page contains file paths and code excerpts. If the repo is private, say so and get a yes before
publishing the page anywhere.
