#!/usr/bin/env python3
"""Total up saved Google Calendar `list_events` results without printing event details.

    python3 calendar_stats.py --year 2026 --me you@example.com --out work/calendar.json page1.json page2.json

A meeting is a timed event with at least one other person that you did not decline.
Pass --me once per address you own: otherwise an event you sent yourself from a second
account counts as a meeting. Overlapping pages are fine, events are de-duplicated by id.
"""
import argparse
import collections
import datetime as dt
import json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--me", action="append", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    me = {m.lower() for m in args.me}

    events, more = {}, []
    for path in args.files:
        with open(path) as f:
            page = json.load(f)
        events.update((e["id"], e) for e in page["events"])
        if page.get("nextPageToken"):
            more.append(path)

    hours_by_month, hours_by_week, by_weekday, people = (collections.Counter() for _ in range(4))
    series = collections.defaultdict(lambda: [0, 0.0])
    meetings, solo_blocks, declined, minutes, longest = 0, 0, 0, 0, None
    days = set()
    for e in events.values():
        if e.get("status") == "cancelled" or "dateTime" not in e["start"]:
            continue
        start = dt.datetime.fromisoformat(e["start"]["dateTime"])
        length = (dt.datetime.fromisoformat(e["end"]["dateTime"]) - start).total_seconds() / 60
        if start.year != args.year:
            continue
        attendees = e.get("attendees", [])
        if any(a.get("self") and a.get("responseStatus") == "declined" for a in attendees):
            declined += 1
            continue
        others = [a for a in attendees if a["email"].lower() not in me and not a.get("resource")]
        if not others:
            solo_blocks += 1
            continue
        meetings += 1
        minutes += length
        days.add(start.date())
        hours_by_month[start.month] += length / 60
        week = start.date() - dt.timedelta(days=start.weekday())
        hours_by_week[week.isoformat()] += length / 60
        by_weekday[start.strftime("%A")] += 1
        for a in others:
            if a.get("responseStatus") != "declined":
                people[a["email"].lower()] += 1
        title = e.get("summary", "(untitled)").strip()
        series[title][0] += 1
        series[title][1] += length / 60
        if longest is None or length > longest["hours"] * 60:
            longest = {"title": title, "hours": round(length / 60, 1), "date": start.date().isoformat()}

    rounded = lambda counter: {k: round(v, 1) for k, v in sorted(counter.items())}
    out = {
        "meetings": meetings, "hours": round(minutes / 60, 1), "days_with_meetings": len(days),
        "declined": declined, "solo_blocks": solo_blocks, "longest": longest,
        "hours_by_month": rounded(hours_by_month),
        "busiest_weeks": [(w, round(h, 1)) for w, h in hours_by_week.most_common(5)],
        "by_weekday": dict(by_weekday.most_common()),
        "top_series": [{"title": t, "times": n, "hours": round(h, 1)}
                       for t, (n, h) in sorted(series.items(), key=lambda s: -s[1][0])[:15]],
        "people": people.most_common(15), "different_people": len(people),
        "pages_with_more_results": more,
    }
    with open(args.out, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(f"{meetings} meetings, {out['hours']} hours -> {args.out}")
    if more:
        print("These pages had a nextPageToken; make sure a later file covers the rest:", *more)


if __name__ == "__main__":
    main()
