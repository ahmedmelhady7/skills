#!/usr/bin/env python3
"""Collect one person's GitHub year through `gh api` search and write it as JSON.

    python3 github_stats.py --year 2026 --out work/github.json [--login NAME] [--until YYYY-MM-DD]

Uses only the REST search endpoints, so it works where GraphQL is blocked. It sees
what the current `gh` login can see: the output lists every repo it counted, so a
missing one is visible. Search returns at most 1,000 results a query, so a range that
overflows is split in half until it fits. Few queries matter here: GitHub allows about
30 searches a minute, and waiting on that limit is what makes a run slow.
"""
import argparse
import collections
import concurrent.futures
import datetime as dt
import json
import subprocess
import sys
import time


def gh(path, **params):
    cmd = ["gh", "api", "-X", "GET", path]
    for key, value in params.items():
        cmd += ["-f", f"{key}={value}"]
    for attempt in range(8):
        run = subprocess.run(cmd, capture_output=True, text=True)
        if run.returncode == 0:
            return json.loads(run.stdout)
        error = run.stderr + run.stdout
        if not any(s in error.lower() for s in ("rate limit", "secondary", "403", "429", "502", "503")):
            sys.exit(f"gh api {path} failed: {error.strip()[:400]}")
        # wait for the search window to reset rather than guessing; it lasts a minute
        limits = subprocess.run(["gh", "api", "rate_limit"], capture_output=True, text=True)
        reset = json.loads(limits.stdout)["resources"]["search"]["reset"] if limits.returncode == 0 else 0
        wait = min(max(reset - time.time(), 3), 60) + attempt * 2
        print(f"  waiting {wait:.0f}s for the search limit", file=sys.stderr)
        time.sleep(wait)
    sys.exit(f"gh api {path}: still rate limited after 8 tries")


def search(kind, query, field, start, end, warnings):
    """Every match for `query` with `field` between two dates, inclusive."""
    q = f"{query} {field}:{start}..{end}"
    items, page = [], 1
    while True:
        data = gh(f"search/{kind}", q=q, per_page=100, page=page)
        if page == 1 and data["total_count"] > 1000:
            if start < end:
                middle = start + (end - start) // 2
                return (search(kind, query, field, start, middle, warnings)
                        + search(kind, query, field, middle + dt.timedelta(days=1), end, warnings))
            warnings.append(f"{data['total_count']} matches in one day, only 1,000 readable: {q}")
        if data.get("incomplete_results"):
            warnings.append(f"GitHub returned partial results for: {q}")
        items += data["items"]
        if len(data["items"]) < 100 or page == 10:
            return items
        page += 1


def repo_of(item):
    return item["repository_url"].split("/repos/")[1]


def longest_streak(days):
    best, run, previous = (0, None, None), [], None
    for day in sorted(dt.date.fromisoformat(d) for d in days):
        run = run + [day] if previous and (day - previous).days == 1 else [day]
        if len(run) > best[0]:
            best = (len(run), run[0].isoformat(), run[-1].isoformat())
        previous = day
    return {"days": best[0], "from": best[1], "to": best[2]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--login")
    ap.add_argument("--until", help="last day to count, default today or 31 December")
    args = ap.parse_args()

    login = args.login or gh("user")["login"]
    until = min(dt.date.fromisoformat(args.until) if args.until else dt.date.today(),
                dt.date(args.year, 12, 31))
    warnings = []
    searches = {
        "commits": ("commits", f"author:{login}", "author-date"),
        "prs": ("issues", f"type:pr author:{login}", "created"),
        "reviews": ("issues", f"type:pr reviewed-by:{login} -author:{login}", "created"),
        "issues": ("issues", f"type:issue author:{login}", "created"),
    }
    with concurrent.futures.ThreadPoolExecutor(len(searches)) as pool:
        jobs = {name: pool.submit(search, *spec, dt.date(args.year, 1, 1), until, warnings)
                for name, spec in searches.items()}
        found = {name: job.result() for name, job in jobs.items()}
    commits = {c["sha"]: c for c in found["commits"]}  # the same commit can appear in a fork
    prs, reviews, issues = ({i["id"]: i for i in found[k]} for k in ("prs", "reviews", "issues"))

    by_day, by_month, by_hour, by_weekday, by_repo = (collections.Counter() for _ in range(5))
    repo_months = collections.defaultdict(set)
    co_authored, latest, first = 0, None, None
    for c in commits.values():
        # author.date keeps the offset the commit was made in, so this is local time
        when = dt.datetime.fromisoformat(c["commit"]["author"]["date"].replace("Z", "+00:00"))
        repo, message = c["repository"]["full_name"], c["commit"]["message"]
        by_day[when.date().isoformat()] += 1
        by_month[when.month] += 1
        by_hour[when.hour] += 1
        by_weekday[when.strftime("%A")] += 1
        by_repo[repo] += 1
        repo_months[repo].add(when.month)
        co_authored += "co-authored-by: claude" in message.lower()
        entry = {"at": when.isoformat(), "repo": repo, "message": message.splitlines()[0][:100]}
        # "latest night" counts from 05:00, so 03:00 is later than 23:00
        if latest is None or (when.hour - 5) % 24 * 60 + when.minute > latest[0]:
            latest = ((when.hour - 5) % 24 * 60 + when.minute, entry)
        if first is None or when.isoformat() < first["at"]:
            first = entry

    merged = [p for p in prs.values() if p["pull_request"].get("merged_at")]
    hours_to_merge = sorted(
        (dt.datetime.fromisoformat(p["pull_request"]["merged_at"].replace("Z", "+00:00"))
         - dt.datetime.fromisoformat(p["created_at"].replace("Z", "+00:00"))).total_seconds() / 3600
        for p in merged)
    most_discussed = max(prs.values(), key=lambda p: p["comments"], default=None)
    count_repos = lambda items: dict(collections.Counter(map(repo_of, items)).most_common())
    count_months = lambda items: {m: n for m, n in sorted(
        collections.Counter(int(i["created_at"][5:7]) for i in items).items())}

    out = {
        "login": login, "year": args.year, "until": until.isoformat(),
        "commits": {
            "total": len(commits), "active_days": len(by_day), "streak": longest_streak(by_day),
            "by_day": dict(sorted(by_day.items())), "by_month": dict(sorted(by_month.items())),
            "by_hour": {h: by_hour[h] for h in range(24)}, "by_weekday": dict(by_weekday.most_common()),
            "by_repo": dict(by_repo.most_common()),
            "months_per_repo": {r: sorted(m) for r, m in repo_months.items()},
            "busiest_day": by_day.most_common(1)[0] if by_day else None,
            "latest_night": latest and latest[1], "first": first,
            "co_authored_by_claude": co_authored,
        },
        "prs": {
            "opened": len(prs), "merged": len(merged), "by_repo": count_repos(prs.values()),
            "by_month": count_months(prs.values()),
            "median_hours_to_merge": round(hours_to_merge[len(hours_to_merge) // 2], 1) if merged else None,
            "most_discussed": most_discussed and {
                "title": most_discussed["title"], "repo": repo_of(most_discussed),
                "number": most_discussed["number"], "comments": most_discussed["comments"]},
        },
        "reviews": {"prs_reviewed": len(reviews), "by_repo": count_repos(reviews.values()),
                    "by_month": count_months(reviews.values()),
                    "authors": dict(collections.Counter(
                        p["user"]["login"] for p in reviews.values()).most_common(10))},
        "issues": {"opened": len(issues), "by_repo": count_repos(issues.values())},
        "warnings": sorted(set(warnings)),
    }
    with open(args.out, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(f"{len(commits)} commits, {len(prs)} PRs, {len(reviews)} reviews, "
          f"{len(issues)} issues -> {args.out}")


if __name__ == "__main__":
    main()
