# Tree checks and exchange

## Optional working extract

Use [example.json](example.json) as a synthetic starting point. This is a small graph for checking links. Keep the full evidence ledger, event dates, alternative hypotheses, relationship periods and privacy decisions alongside it. Do not treat the extract as a backup or shareable copy.

Use UTF-8 JSON with unique keys and exactly two arrays, `people` (non-empty) and `links` (may be empty). Only the following fields are accepted.

- Each person requires a unique case-sensitive `id` (one or more ASCII letters, digits, hyphens or underscores) and non-blank `name`. Optional `aliases` is a list of non-blank attested names. Optional `born` and `died` are integer years 1–9999 on a common calendar. Omit uncertain years. Multiple people may have the same name.
- Each link requires `from`, `to` (existing IDs), `role`, `status` and `citation` (non-blank locator or evidence ledger key). Use one row per role and pair. Put multiple citations in the ledger. Point from adult to child for `biological`, `adoptive`, `step` or `guardian`. Enter a symmetric `partner` link once. Use `supported`, `probable`, `possible` or `unresolved` for status.

From the skill folder, with Python 3.8 or later, run

```sh
python3 scripts/validate_tree.py references/example.json
python3 -B scripts/test_validate_tree.py
```

Replace the example path with your extract. The example produces one review item. Rows start at zero. Exit 0 means no structural errors, 1 means invalid structure and 2 means usage or input failure. The checker reads locally without changing the tree.

Errors include unknown fields, missing references, duplicate or self links, death before birth, biological parents born in or after the child's birth year and cycles in biological ancestry. All proposed biological links count. Test mutually exclusive scenarios in separate extracts if their union is impossible. Review items flag provisional links and more than two biological parents. The script cannot verify citations, identities, other role chronology, privacy or historical truth.

## Review and exchange

1. Trace representative paths in both directions. Check each generation's evidence, isolated profiles, namesakes, alias lookup, unusual ages, overlapping households and changes of parental role. Two branches can reach the same ancestor without a cycle. Keep competing candidates visibly separate from established lines.
2. Export a copy from the authoritative system. Agree the recipient's GEDCOM version and character encoding. Map people and families to stable cross-references. Check links from individuals to families and back. Preserve multiple names, date qualifiers, source citations and parent roles where supported. Omit disputed links from a confirmed-only export. Document any flattened roles or omitted facts in a companion report.
3. Reimport into an empty local tree. Compare counts and actual relationship pairs by role against the intended subset. Check a multi-partner family, diacritics, uncertain dates, source pointers and notes where present. Account for regenerated IDs. Report any loss or untested compatibility. The bundled script does not read GEDCOM.
4. Before any authorised release, inspect the actual files for identifying relatives, inferred living connections, notes, embedded media, paths, metadata and private source links. Recheck references after filtering. A hidden profile in a viewer can still be present in downloaded data.

## Offline viewer

From the skill folder, try the fictional example with a new output path.

```sh
python3 -B scripts/view_tree.py references/example.json private-tree.html
```

For real data, keep the input and output in your private workspace outside any publishing folder. Open the file locally, search for an alias, select a profile and follow a link in both directions. Expand Evidence to check its citation. The viewer shows one immediate family at a time. Search hides directory entries only. All people, including unresolved candidates, are embedded in the file. The viewer does not redact, upload or replace existing files.
