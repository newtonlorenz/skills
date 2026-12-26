# Add a skill

Start with a job you have done more than once. Explain what a good result looks like and give someone else a way to check it. [Suggest the idea](https://github.com/newtonlorenz/skills/issues/new?template=idea.yml) if you want feedback first.

1. Give the skill a stable, lowercase, hyphenated folder at the repository root, next to [impact-sprint](impact-sprint/). Keep each skill independently installable. Only put files the agent needs inside the folder.
2. Add `SKILL.md` with YAML frontmatter. Use an unquoted `name` matching the folder and a one-line `description`. Explain when to use it, what it may change and how to verify the result. Keep scripts and references relative to the skill folder.
3. Put the reader’s guide in `docs/<name>.md`. Include a selective install command for each supported agent, a prompt to try, what changes, an example result and limitations. Put demos in `examples/` and share images in `docs/media/`.
4. Add an entry to [catalogue.json](catalogue.json). The example is the text following the command. Regenerate the alphabetical table and check local links.

```sh
python3 scripts/catalogue.py --write
python3 scripts/catalogue.py
npx skills add . --list
```

Test the skill on a disposable project. Try both a normal task and a case where the agent should leave something alone. In the pull request include the commands, observed outcomes, untested agents and any new dependencies. Only include material you can share publicly. Scrub personal paths, credentials, private prompts and client information.

[Back to the catalogue](README.md#catalogue)
