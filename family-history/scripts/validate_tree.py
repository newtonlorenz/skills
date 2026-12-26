#!/usr/bin/env python3
"""Read a local family-history JSON file and report structural issues by row."""
import argparse
import json
import re
from collections import defaultdict, deque
from pathlib import Path


def reject(_):
    raise ValueError("invalid input")


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            reject(key)
        result[key] = value
    return result


def label(value):
    return isinstance(value, str) and bool(value.strip())


def check(tree):
    errors, warnings = [], []
    if (not isinstance(tree, dict) or set(tree) != {"people", "links"}
            or not all(isinstance(v, list) for v in tree.values()) or not tree["people"]):
        return ["expected a non-empty people array and a links array"], warnings

    people = {}
    for index, person in enumerate(tree["people"]):
        row = f"people[{index}]"
        if not isinstance(person, dict) or set(person) - {"id", "name", "aliases", "born", "died"}:
            errors.append(row + " invalid person or unknown field")
            continue
        pid = person.get("id")
        if not isinstance(pid, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", pid):
            errors.append(row + " invalid id")
            continue
        if pid in people:
            errors.append(row + " duplicate id")
            continue
        if not label(person.get("name")):
            errors.append(row + " missing name")
        aliases = person.get("aliases", [])
        if not isinstance(aliases, list) or not all(map(label, aliases)):
            errors.append(row + " invalid aliases")
        years = [person[k] for k in ("born", "died") if k in person]
        if any(type(y) is not int or not 1 <= y <= 9999 for y in years):
            errors.append(row + " invalid year")
            continue
        if len(years) == 2 and years[0] > years[1]:
            errors.append(row + " death before birth")
        people[pid] = person

    seen = set()
    children = defaultdict(list)
    degree = dict.fromkeys(people, 0)
    for index, link in enumerate(tree["links"]):
        row = f"links[{index}]"
        if not isinstance(link, dict) or set(link) != {"from", "to", "role", "status", "citation"}:
            errors.append(row + " incorrect link fields")
            continue
        a, b, role = link["from"], link["to"], link["role"]
        if not all(label(x) and x in people for x in (a, b)):
            errors.append(row + " unknown endpoint")
            continue
        if a == b:
            errors.append(row + " self-link")
            continue
        if role not in ("biological", "adoptive", "step", "guardian", "partner"):
            errors.append(row + " invalid role")
            continue
        if link["status"] not in ("supported", "probable", "possible", "unresolved"):
            errors.append(row + " invalid status")
        elif link["status"] != "supported":
            warnings.append(row + " provisional link")
        if not label(link["citation"]):
            errors.append(row + " missing citation")
        key = (role, *sorted((a, b))) if role == "partner" else (role, a, b)
        if key in seen:
            errors.append(row + " duplicate link")
        seen.add(key)
        if role == "biological":
            children[a].append(b)
            degree[b] += 1
            if degree[b] > 2:
                warnings.append(row + " review competing biological parents")
            if people[a].get("born", 0) >= people[b].get("born", 10000):
                errors.append(row + " biological parent not older than child")
    queue = deque(p for p in degree if not degree[p])
    while queue:
        for child in children[queue.popleft()]:
            degree[child] -= 1
            if not degree[child]:
                queue.append(child)
    if any(degree.values()):
        errors.append("biological ancestry cycle including any provisional links")
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path)
    args = parser.parse_args()
    try:
        tree = json.loads(args.tree.read_text(encoding="utf-8"),
                          object_pairs_hook=unique, parse_constant=reject)
    except (OSError, ValueError, RecursionError):
        parser.error("cannot read unique-key UTF-8 JSON")
    errors, warnings = check(tree)
    for message in errors:
        print("ERROR", message)
    for message in warnings:
        print("REVIEW", message)
    print(f"{len(errors)} errors, {len(warnings)} review items")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
