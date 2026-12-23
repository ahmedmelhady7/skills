---
name: year-in-review
description: Make a personal year-in-review recap in the style of Spotify Wrapped, YouTube Recap or Raycast Wrapped, with a tap-through story and a set of image cards drawn from the person's own numbers. Collects from whatever is connected (GitHub, calendar, Claude Code sessions, Jira, Notion, email and more), and lets them leave sources out before anything is read. Use when someone asks for their year in review, their "wrapped", a recap of their year, quarter or month, or shareable cards about what they did, even if they don't say "wrapped". Not for a written performance review, a team status report or a dashboard.
---

# Year in review

Produce a story page (`index.html`) and one 1080×1920 PNG per card. The pictures are the data: 300 reviews is 300 dots. That is what makes the recap feel like theirs, so every mark and every claim has to come from a real count.

## 1. Agree on the sources first

Work out what is connected without reading any of it: look at the available tools and connectors, and check `gh api user`. Then ask once, before collecting:

- **Sources.** List every source you found with what you would take from it, for example "Google Calendar: meeting counts and hours". All are on by default. Ask which to leave out.
- **Audience.** Just them (real names), or safe to share (private repos, clients and coworkers get neutral labels).

Skip whatever they already answered: "my wrapped, without Gmail" settles the sources. A source they leave out is not opened at all, not even for a count.

The period defaults to 1 January to today. For another period, say so on the cards.

## 2. Collect counts

Read [references/sources.md](references/sources.md) for how each source counts, and where it can't. Work in a temporary folder, and run independent collections at the same time.

```bash
python3 <skill>/scripts/github_stats.py --year 2026 --out work/github.json
python3 <skill>/scripts/calendar_stats.py --year 2026 --me <each address they own> --out work/calendar.json <saved results>
```

Take counts, dates and titles. Leave message bodies, transcripts and file contents alone; a recap doesn't need them. Keep health, religion, money, family and job-hunting details off the cards even if a title mentions them, unless the person asks for them.

If a source can't give a true total, leave it out and say why at the end. Never estimate, and never scale up a sample.

## 3. Find the story

Look for what would surprise them: a ratio (two reviews for every PR opened), a turn in the year, one extreme day, a habit, a person they met with most. Pick 8 to 10 cards, open with the year and end with `summary`. Drop a source with nothing to say rather than give it a dull card.

Include one card that names their type, such as "The Gatekeeper", with the number that earns it.

Write to them as "you", in short plain sentences. The headline says the finding, not the topic. Calculate every ratio and percentage in code. Check words like "most", "first" and "a third" the same way: they are claims too. State a 5am commit as a fact and leave out the joke about their sleep.

## 4. Write `recap.json` and render

```json
{
  "name": "Sam", "year": 2026,
  "cards": [
    {"scene": "rings", "value": "41", "headline": "commits in one day",
     "note": "Tuesday 12 May, your busiest day. One ring each.",
     "source": "GitHub, 1 January to 20 December 2026", "data": {"n": 41}}
  ]
}
```

`headline`, `source` and `data` are required. `value` is the giant text, `note` is one or two short sentences. `size` sets the starting size of `value` (default 300), and `theme` swaps the colours: tomato, indigo, lime, pink, navy, yellow, green, blue, aubergine.

| Scene | Good for | `data` |
| :-- | :-- | :-- |
| `sunburst` | the whole year, a ray per day | `days`: `{"2026-01-04": 3}` |
| `dots` | two related counts, up to about 2,500 in all | `inner`, `outer`: `{"label", "n"}` |
| `towers` | a turn in the year | `values`: 12 numbers; `highlight`: months to pick out, 1 to 12 |
| `slabs` | top projects, people or channels | `items`: up to 6 `{"name", "n"}`, largest first; `unit` |
| `clock` | time of day | `hours`: 24 numbers; `hand`: `"23:40"` |
| `rings` | one extreme, up to about 150 | `n` |
| `tally` | something repeated, up to about 400 | `n` |
| `sparks` | a count that builds up, up to about 700 | `groups`: up to 12 `{"label", "n"}` in time order |
| `arches` | the type card | `values`: up to 12 numbers |
| `summary` | the last card | `stats`: 5 or 6 `{"value", "label"}`; `days` |

The number of marks must equal the number on the card. If a count is too big for a scene, use another scene.

```bash
python3 <skill>/scripts/render.py work/recap.json --out year-in-review-2026
```

## 5. Look, then hand over

Open `overview.png`, then any card that looks tight at full size. Check for clipped or overlapping text, and check each number against the collected files once more.

Give them `overview.png` and `index.html` to look at, and the numbered PNGs to post. Then say, briefly:

- which sources were used, left out, or couldn't be counted
- anything they'd expect to see that the numbers miss, such as an organization the GitHub login can't see

The page contains the same data as the cards, so a "just me" recap stays private in either form. Don't publish or upload it unless they ask. If they later want to post it, make a new safe-to-share set instead of cropping the private one.
