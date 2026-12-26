[← All skills](../README.md#catalogue)

![Family History. Trace a family tree back to its sources.](media/family-history-banner.png)

**Two children share a name. Which one grew up to be the watch repairer on Bell Lane?** Family History compares family accounts, scans and archival records. It shows which links the evidence supports, where two people might have been confused and what to check next.

[Read the instructions](../family-history/SKILL.md) · [Try the fictional investigation](../family-history/references/worked-example.md) · [Explore the offline viewer](../family-history/references/tree.md#offline-viewer)

## Get started

Choose the command for your agent, or [install manually](../README.md#install).

```sh
# Codex
npx skills add newtonlorenz/skills --skill family-history -a codex

# Claude Code
npx skills add newtonlorenz/skills --skill family-history -a claude-code
```

Open the cloned repository and try the fictional example before using personal data.

```text
$family-history Read the six invented records in family-history/references/worked-example.md.
Compare the two children. Which record links the apprentice to the workshop?
Who belongs in the tree as a guardian, and which parents are still unknown?
```

In Claude Code, use `/family-history`. For your own research, start with one disputed link.

```text
/family-history Compare the two households in these scans. Work on a private copy.
Cite each relationship, keep uncertain identities separate and show me
which record would most help settle the question. Check the export.
```

## What a good answer looks like

In the [invented records](../family-history/references/worked-example.md), the original apprentice roll ties a birth year and guardian to the workshop address. The index and the roll describe the same source. The guardian stays a guardian. A wedding witness with the other child’s surname is a clue worth following, but the watch repairer’s parents remain unknown.

## Try the offline viewer

With Python 3, run these commands from the repository root using the [fictional tree](../family-history/references/example.json). Choose a fresh output filename.

```sh
python3 -B family-history/scripts/validate_tree.py family-history/references/example.json
python3 -B family-history/scripts/view_tree.py family-history/references/example.json demo-tree.html
```

Expect zero structural errors and one provisional relationship to review. Open the HTML locally, search for **A. Example**, follow the link to Example B and expand **Evidence**. The checker verifies structure. Historical conclusions still depend on the records.

**Keep personal records private.** Use a separate private folder for real trees. The offline viewer embeds every supplied profile and citation. Filtering hides entries on screen only. Check your agent’s data settings before supplying documents, and keep family details out of public issues, screenshots and commits.

[Tree export checks](../family-history/references/tree.md) · [Working with family archives](../family-history/references/family-archive.md) · [Sharing graphics](share.md)
