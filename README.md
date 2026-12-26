![Skills for Codex and Claude Code by newtonlorenz](docs/media/skills-banner.png)

**Which record proves a family connection? Which change actually sped up the build?** Pick a skill, tell it where to work and decide what it can change. Each skill comes with a short guide, a prompt to try and a way to judge the result.

[Browse skills](#catalogue) · [Install](#install) · [Share a result](https://github.com/newtonlorenz/skills/issues/new?template=result.yml) · [Suggest a skill](https://github.com/newtonlorenz/skills/issues/new?template=idea.yml)

## Catalogue

<!-- catalogue:start -->
| Skill | When to use it | Try it in Codex |
| --- | --- | --- |
| [**Family History**](docs/family-history.md) | Two records disagree. Trace relationships to their sources and keep namesakes separate. | `$family-history compare these records` |
| [**Impact Sprint**](docs/impact-sprint.md) | You have spare tokens and a slow project. Find the bottleneck, test a fix and see what it costs. | `$impact-sprint audit only` |
<!-- catalogue:end -->

In Claude Code, start the same prompt with `/` instead of `$`.

## Install

Run this in your project to install from the collection with the [skills CLI](https://github.com/vercel-labs/skills). Use Node.js 22.20 or newer.

```sh
npx skills add newtonlorenz/skills
```

To install **one skill**, pick a command below. Substitute `family-history` for `impact-sprint` to install Family History.

```sh
# Codex
npx skills add newtonlorenz/skills --skill impact-sprint -a codex

# Claude Code
npx skills add newtonlorenz/skills --skill impact-sprint -a claude-code
```

<details>
<summary>Install manually or use a skill across all your projects</summary>

[Download the ZIP](https://github.com/newtonlorenz/skills/archive/refs/heads/main.zip) and extract it. Copy the complete folder for the skill you want, including its `SKILL.md`, into one of these directories.

| Agent | This project | All projects |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills/) | `.claude/skills/` | `~/.claude/skills/` |

For example, the personal Codex installation ends at `~/.agents/skills/impact-sprint/SKILL.md`. Start a new session in your project after copying.

</details>

## Try a worked example

**Family History** · Two children share a name. An apprenticeship record connects one to a watch repair shop. Can you tell which child, and who their parents were? [Follow the six fictional records →](docs/family-history.md#what-a-good-answer-looks-like)

**Impact Sprint** · Got tokens left before a reset?

Try a read-only pass first. In Codex, paste this after installing Impact Sprint.

```text
$impact-sprint audit only. Spend up to 30 minutes finding the slowest
part of our build. Show me what you measured and the first fix you'd try.
```

If the evidence looks good, ask for a local fix. [See the measured example and the memory trade-off →](docs/impact-sprint.md#what-a-fix-looks-like)

## Help shape the collection

[Share a result](https://github.com/newtonlorenz/skills/issues/new?template=result.yml) with the workload, before and after, and what got worse. A fix you rejected is useful too. Leave out private code, logs and family records.

**Star the repo** to find it again, [suggest a recurring task](https://github.com/newtonlorenz/skills/issues/new?template=idea.yml) or [contribute a skill](CONTRIBUTING.md). [Sharing graphics](docs/share.md) are available for posts and demos.
