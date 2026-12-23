#!/usr/bin/env python3
"""Validate an explainer page against the git repo you run this in.

Usage: python3 check.py <page.html>
"""
import json
import re
import subprocess
import sys
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit(__doc__)


def git(*args):
    run = subprocess.run(["git", "-c", "core.quotePath=off", *args], capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(f"git {args[0]} failed: {run.stderr.strip()}")
    return run.stdout


ROOT = Path(git("rev-parse", "--show-toplevel").strip()).resolve()
html = Path(sys.argv[1]).read_text(encoding="utf-8")
block = re.search(r'<script type="application/json" id="explainer-data">(.*?)</script>', html, re.S)
if not block:
    raise SystemExit("No explainer-data block")
data = json.loads(block[1])
problems, cited = [], set()


def need(ok, message):
    if not ok:
        problems.append(message)
    return ok


def fields(item, names, where):
    for name in names:
        need(isinstance(item.get(name), str) and item[name].strip(), f"{where}: missing '{name}'")


def index(items, where):
    found = {}
    for item in items:
        key = item.get("id", "")
        need(re.fullmatch(r"[a-z][a-z0-9-]*", key) and key not in found, f"{where}: invalid or duplicate id '{key}'")
        found[key] = item
    return found


def cite(item, where):
    paths = item.get("source") or []
    need(paths, f"{where}: no source cited")
    for path in paths:
        full = (ROOT / path).resolve()
        if need(full != ROOT and full.is_relative_to(ROOT) and full.exists(), f"{where}: source not in the repo: {path}"):
            cited.add(path.rstrip("/"))


missing = [key for key in ("meta", "lines", "stations", "journeys") if not data.get(key)]
if "folders" not in data:  # may be empty in a flat repo
    missing.append("folders")
if missing:
    raise SystemExit(f"Empty or missing: {', '.join(missing)}")
fields(data["meta"], ("title", "pitch", "commit", "updated"), "meta")
lines, stations = index(data["lines"], "lines"), index(data["stations"], "stations")
index(data["journeys"], "journeys")

placed = set()
for key, line in lines.items():
    stops = line.get("stations", [])
    fields(line, ("name",), f"line {key}")
    need(line.get("color") in range(1, 6), f"line {key}: color must be 1 to 5")
    need(len(stops) == len(set(stops)), f"line {key}: repeats a station")
    for stop in stops:
        need(stop in stations, f"line {key}: unknown station '{stop}'")
    # The map draws each line as a row that can join earlier rows only at its ends.
    need(set(stops) - placed, f"line {key}: needs a station of its own")
    shared = [stop for stop in stops if stop in placed]
    need(len(shared) <= 1 and (not shared or shared[0] in (stops[0], stops[-1])),
         f"line {key}: may share one station with earlier lines, as its first or last stop")
    placed |= set(stops)
for key, station in stations.items():
    fields(station, ("name", "summary"), f"station {key}")
    need(key in placed, f"station {key}: not on any line")
    cite(station, f"station {key}")

walked = set()
for journey in data["journeys"]:
    where = f"journey {journey['id']}"
    fields(journey, ("name", "result"), where)
    if not need(journey.get("line") in lines, f"{where}: unknown line"):
        continue
    walked.add(journey["line"])
    need(journey.get("steps"), f"{where}: no steps")
    for step in journey.get("steps", []):
        label = f"{where} step {step.get('station')}"
        need(step.get("station") in lines[journey["line"]]["stations"], f"{label}: station is not on its line")
        fields(step, ("title", "body", "code", "say"), label)
        cite(step, label)
    for key, scenario in index(journey.get("scenarios", []), where).items():
        label = f"{where} scenario {key}"
        fields(scenario, ("label", "result"), label)
        fields(scenario.get("step", {}), ("title", "body", "code", "say"), label)
        need(scenario.get("stopAt") in [s.get("station") for s in journey.get("steps", [])], f"{label}: stopAt is not one of its steps")
        if "source" in scenario.get("step", {}):
            cite(scenario["step"], label)
for key in lines.keys() - walked:
    problems.append(f"line {key}: no journey")

# Drift: what the repo has that the page doesn't know about yet.
tops = {path.split("/")[0] for path in git("-C", str(ROOT), "ls-files").splitlines() if "/" in path and not path.startswith(".")}
described = set()
for folder in data["folders"]:
    fields(folder, ("path", "about"), "folder")
    described.add(folder.get("path", "").rstrip("/"))
problems += [f"drift: folder {name} is not described" for name in sorted(tops - described)]
problems += [f"drift: described folder {name} does not exist" for name in sorted(described) if not (ROOT / name).is_dir()]
changed = git("-C", str(ROOT), "diff", "--name-only", "--no-renames", f"{data['meta']['commit']}..HEAD").splitlines()
for path in sorted(cited):
    if any(name == path or name.startswith(path + "/") for name in changed):
        problems.append(f"drift: {path} changed since {data['meta']['commit']}")

if problems:
    raise SystemExit("\n".join(problems))
print("OK")
