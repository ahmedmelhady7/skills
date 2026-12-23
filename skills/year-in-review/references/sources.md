# How each source counts

Every source has its own way of being quietly incomplete. Check the limits here before a number goes on a card.

## GitHub

`scripts/github_stats.py` needs a signed-in `gh`. It returns commits, PRs, reviews and issues by day, month, hour, weekday and repo, plus the longest streak, busiest day and latest night.

- **It sees only what the login can see.** Compare `by_repo` with repos named elsewhere, such as in session titles or tickets. Tell the person if an organization is missing.
- Search counts commits on default branches, linked to the account's email addresses. Unmerged branches and unlinked addresses are missing.
- `prs_reviewed` counts PRs opened in the period that they reviewed, not single reviews.
- `latest_night` is the commit closest to 05:00, in the time zone it was made in.
- A large year takes about two minutes where searches are throttled. Let it wait; restarting makes it slower.
- Read `warnings`. "Partial results" means GitHub timed out: run it again later and compare the totals.
- Their share of a team's PRs: count `type:pr org:<org> created:<range>`, and compare it with reviews in that org's repos only.

## Calendar

List events for the whole period, 250 a page, and follow `nextPageToken`. Results are usually big enough to be saved to a file: pass those files to `scripts/calendar_stats.py` instead of reading them.

- Pass `--me` for every address they own, or notes to self count as meetings.
- Use their own calendar. Skip subscribed ones such as holidays and prayer times.
- An invitation is not attendance. Say "on your calendar" when it matters.

## Claude Code sessions and artifacts

If a tool lists sessions, page through all of them and count by `created_at`. It covers cloud and Remote Control sessions, not purely local ones, so name it that way on the card. Titles and dates are enough; don't open transcripts. Artifacts have only an updated date, so count those updated in the period.

## Jira

Ask for counts, not issues:

- Done: `assignee = currentUser() AND statusCategory = Done AND statusCategoryChangedDate >= "2026-01-01"`. The `resolved` field is often never set, and then returns 0.
- Filed: `reporter = currentUser() AND created >= "2026-01-01"`

A connection covers certain sites only. Tickets on another site are missing.

## Notion

Search with an empty query, filtered to pages created by `me` in the period. A search stops at 50 with no warning, so if you get 50, split the dates and remove duplicates. Take out template and onboarding pages, which are often created in one burst on the day the account was made.

## Gmail

Count threads page by page with IDs only. Ignore `resultCountEstimate`, which is a guess. `in:sent` is usually small enough to count, while received mail usually isn't and says little about the person.

## Slack

Search returns 20 messages a page with no total, so a busy year can't be counted. Leave it out unless paging to the end is realistic.

## Drive

Files they own, by `createdTime`, following the page token. Uploads and automatic exports count too, so look at the titles before calling them "documents you wrote".

## Anything else

Use a source if it gives a complete count, or a list you can page to the end, with dates. Test it on one month first. Good candidates are music, reading, fitness, time tracking, design and deploy tools. Exports count as well: Spotify, YouTube and Apple Health all let people download their history.
