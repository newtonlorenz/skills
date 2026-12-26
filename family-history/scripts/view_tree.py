#!/usr/bin/env python3
"""Build a new self-contained private HTML viewer from a checked JSON tree."""
import argparse
import json
import os
from collections import defaultdict
from html import escape
from pathlib import Path

from validate_tree import check, reject, unique

HEAD = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Private family tree</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:70rem;padding:1.2rem;background:#f6f4eb;color:#172e2c;font:1rem/1.55 system-ui;overflow-wrap:anywhere}
h1,h2{font:2rem Georgia,serif;margin:.5rem 0}h3{font-size:.95rem;margin-bottom:.3rem}
a{color:#145c56;text-underline-offset:.2em}input{width:100%;padding:.7rem;font:inherit}
article{margin:1rem 0;padding:1rem;background:white;border-top:3px solid #37746d}
article:target{outline:3px solid #37746d}nav{max-height:12rem;overflow:auto}
nav a{display:block;padding:.3rem}nav a[hidden]{display:none}
section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(17rem,100%),1fr));gap:1rem}
aside{border-left:2px solid #b1cfc7;padding:.45rem;margin-bottom:.55rem}
strong{color:#864214}small{display:block}summary{cursor:pointer}
</style><body id="top"><h1>Family tree</h1>
<p>Private working copy · Contains all supplied names and citations. Search filters the directory only.</p>
<label>Find by name, alias or ID<input type="search" autocomplete="off"></label>
<p role="status"></p><nav aria-label="People">"""
END = """<script>
const field=document.querySelector('input'), entries=document.querySelectorAll('nav a');
function fold(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}
function filter(){
 let n=0;
 for(const e of entries){e.hidden=!fold(e.textContent).includes(fold(field.value.trim()));if(!e.hidden)n++}
 document.querySelector('[role=status]').textContent=n+' of '+entries.length+' profiles';
}
field.addEventListener('input',filter);filter();
</script></body></html>"""


def render(tree):
    people = {p["id"]: p for p in tree["people"]}
    groups = defaultdict(lambda: defaultdict(list))
    for link in tree["links"]:
        a, b = link["from"], link["to"]
        pair = link["role"] == "partner"
        groups[a]["Partners" if pair else "Children and wards"].append((b, link))
        groups[b]["Partners" if pair else "Parents and guardians"].append((a, link))

    def title(pid):
        person = people[pid]
        names = " · ".join([person["name"], *person.get("aliases", []), pid])
        return escape(names)

    ids = sorted(people, key=lambda i: people[i]["name"].casefold())
    yield HEAD
    for pid in ids:
        yield f'<a href="#p-{pid}">{title(pid)}</a>'
    yield '</nav><main>'
    for pid in ids:
        person = people[pid]
        yield f'<article id="p-{pid}" tabindex="-1"><a href="#top">Directory ↑</a>'
        yield f'<h2>{escape(person["name"])}</h2><small>{title(pid)}</small>'
        yield ' · '.join(f'{key.title()} {person[key]}' for key in ('born', 'died') if key in person)
        yield '<section>'
        for group in ('Parents and guardians', 'Partners', 'Children and wards'):
            if not groups[pid][group]:
                continue
            yield f'<div><h3>{group}</h3>'
            for other, link in groups[pid][group]:
                status = link["status"]
                if status != "supported":
                    status = f'<strong>{status}</strong>'
                yield f'<aside><a href="#p-{other}">{title(other)}</a>'
                yield f'<small>{link["role"]} · {status}</small>'
                yield f'<details><summary>Evidence</summary>{escape(link["citation"])}</details></aside>'
            yield '</div>'
        if not any(groups[pid].values()):
            yield '<p>No recorded links</p>'
        yield '</section></article>'
    yield '</main>'
    yield END


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tree', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    try:
        tree = json.loads(args.tree.read_text(encoding='utf-8'),
                          object_pairs_hook=unique, parse_constant=reject)
        errors, warnings = check(tree)
        if errors:
            parser.error('Invalid tree. Run validate_tree.py for details.')
        if args.output.suffix.lower() != '.html':
            parser.error('Choose a new .html file')
        page = '\n'.join(render(tree)).encode('utf-8')
        with os.fdopen(os.open(args.output, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), 'wb') as out:
            out.write(page)
    except FileExistsError:
        parser.error('Output exists. Choose a new file.')
    except (ValueError, OSError, RecursionError):
        parser.error('Check JSON input and output directory')
    print(f'Private viewer created with {len(warnings)} review items.')


if __name__ == '__main__':
    main()
