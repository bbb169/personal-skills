#!/usr/bin/env python3
"""Filter a JSON array of owner/repo or owner/repo#number keys on stdin."""

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

PUBLIC = "https://raw.githubusercontent.com/bbb169/personal-skills/main/skills/find-oss-issues/"
PRIVATE = Path.home() / ".local/state/find-oss-issues"


def normalize(key):
    if not isinstance(key, str) or not re.fullmatch(
        r"[a-z0-9_-]+/[\w.-]+(?:#[1-9][0-9]*)?", key, re.I | re.ASCII
    ):
        raise ValueError(f"Invalid repository or issue key: {key!r}")
    if key.split("/")[1].split("#")[0] in (".", ".."):
        raise ValueError("Invalid repository name")
    return key.lower()


def fetch(url):
    with urlopen(url, timeout=30) as response:
        return response.read().decode("utf-8")


def public_exclusions(snapshot):
    def read(name):
        return (snapshot / name).read_text(encoding="utf-8") if snapshot else fetch(PUBLIC + name)

    rows = csv.DictReader(read("history/repositories.csv").splitlines())
    if not {"repository", "screen"}.issubset(rows.fieldnames or []):
        raise ValueError("Invalid repository history")
    # Low stars and unconfirmed merges are temporary screening results.
    for row in rows:
        if row["screen"] == "Archived":
            yield normalize(row["repository"])
    lines = read("skipped-issues.md").splitlines()
    if not any(line.startswith("| Issue |") for line in lines):
        raise ValueError("Invalid public skip list")
    for line in lines:
        if line.startswith("|") and not line.startswith(("| Issue |", "| ---")):
            yield normalize(line.split("|")[1].strip().strip("`"))


def local_lines(path):
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                yield line.strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, default=PRIVATE)
    parser.add_argument("--snapshot", type=Path, help="Offline skill directory with public records")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--revisit", action="store_true", help="Bypass historical exclusions")
    mode.add_argument("--record-presented", action="store_true", help="Save delivered issues locally")
    args = parser.parse_args()
    data = json.load(sys.stdin)
    if not isinstance(data, list):
        parser.error("Expected a JSON array")
    keys = [normalize(key) for key in data]
    state = args.state_dir
    presented = state / "presented.txt"
    if args.record_presented:
        if any("#" not in key for key in keys):
            parser.error("Only delivered issue keys can be recorded")
        additions = sorted(set(keys) - set(local_lines(presented)))
        if additions:
            state.mkdir(mode=0o700, parents=True, exist_ok=True)
            with presented.open("a", encoding="utf-8") as file:
                file.writelines(key + "\n" for key in additions)
        return

    aliases = {}
    for line in local_lines(state / "aliases.txt"):
        old, new = map(normalize, line.split())
        if "#" in old + new:
            parser.error("Aliases require repository names")
        aliases[old] = new

    def canonical(key):
        repo, sep, number = key.partition("#")
        visited = set()
        while repo in aliases:
            if repo in visited:
                raise ValueError(f"Circular alias for {repo}")
            visited.add(repo)
            repo = aliases[repo]
        return repo + sep + number

    if not args.snapshot:
        for repo in dict.fromkeys(canonical(k).split("#")[0] for k in keys):
            current = normalize(json.loads(fetch("https://api.github.com/repos/" + repo))["full_name"])
            if current != repo:
                aliases[repo] = current

    blocked = set()
    if not args.revisit:
        blocked.update(map(canonical, public_exclusions(args.snapshot)))
        for path in (presented, state / "excluded.txt"):
            blocked.update(canonical(normalize(k)) for k in local_lines(path))

    counts = Counter()
    eligible = []
    seen = set()
    for key in map(canonical, keys):
        if key in seen:
            counts["duplicate"] += 1
        elif key.split("#")[0] in blocked:
            counts["repository"] += 1
        elif key in blocked:
            counts["issue"] += 1
        else:
            eligible.append(key)
        seen.add(key)
    print(json.dumps({"eligible": eligible, "excluded": counts}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, csv.Error) as error:
        sys.exit(f"Cannot filter candidates: {error}")
