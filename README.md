# Skills

Reusable skills for Codex and Claude Code.

## [Impact Sprint](impact-sprint/SKILL.md)

Got spare tokens and a few projects that could use some attention? Give your coding agent a time budget and ask it to find the changes that would make the biggest difference.

```text
$impact-sprint ../api ../web ../worker
Spend up to two hours. Prioritise slow user journeys and expensive jobs.
Measure the best fixes, make low-risk changes locally and rank the results.
```

The agent checks each project, looks for evidence against its own proposals and tests the changes that hold up. You get one ranked report showing before and after measurements, trade-offs, what changed and what still needs checking.

### Install

[Download the ZIP](https://github.com/newtonlorenz/skills/archive/refs/heads/main.zip) and extract it, or clone the repository.

```sh
git clone https://github.com/newtonlorenz/skills.git
cd skills
```

Copy the entire `impact-sprint` folder into your preferred agent’s skills directory. From the repository root on macOS or Linux, run the block for your agent.

**Codex** · [Skills documentation](https://developers.openai.com/codex/skills/)

```sh
mkdir -p ~/.agents/skills
cp -R -i impact-sprint ~/.agents/skills/
```

**Claude Code** · [Skills documentation](https://code.claude.com/docs/en/skills)

```sh
mkdir -p ~/.claude/skills
cp -R -i impact-sprint ~/.claude/skills/
```

Start a new session in the project you want to improve. The optional [timing calculator](impact-sprint/scripts/compare.py) uses only the Python 3 standard library.

### Choose a run

| Goal | Codex | Claude Code |
| --- | --- | --- |
| Review without editing | `$impact-sprint audit only` | `/impact-sprint audit only` |
| Find and fix local bottlenecks | `$impact-sprint` | `/impact-sprint` |
| Focus on slow builds | `$impact-sprint tests and CI, 30 minutes` | `/impact-sprint tests and CI, 30 minutes` |

A full run can edit local files. Publishing, merging, deleting data and changing account settings require specific authorisation. Time and token budgets guide the agent’s work. Use your client’s limits if you need a hard cap.

### What it investigates

| Area | Questions |
| --- | --- |
| Agent history and evaluations | Is useful history disappearing? Can recurring failures become reproducible tests? |
| Compute and tools | What limits parallel work? Which tool calls account for most of the wait? |
| Runtime and cost | Where do users wait? Which queries, payloads or jobs waste money? |
| Code and backlog | Which code is genuinely redundant? Which issues and PRs still need attention? |
| Tests and CI | Which tests catch real bugs? What determines time to green and runner spend? |

Read [all ten investigations](impact-sprint/references/investigations.md). Inspired by [Theo’s original thread](https://x.com/theo/status/2136193752117252340).

## [Family History](family-history/SKILL.md)

Start with family stories, albums or civil records. Build a tree with sources for each relationship and a short list of the records most likely to settle disputed links.

```text
$family-history Compare the two households in these scans. Build a private tree,
explain which relationships are uncertain and check the export before sharing.
```

From the cloned repository, copy the complete folder for your agent.

**Codex**

```sh
mkdir -p ~/.agents/skills
cp -R -i family-history ~/.agents/skills/
```

**Claude Code**

```sh
mkdir -p ~/.claude/skills
cp -R -i family-history ~/.claude/skills/
```

Start a new session and invoke `$family-history` in Codex or `/family-history` in Claude Code. The optional offline viewer supports name and alias search, relationship navigation and citations. The included Python checker tests the structure of a tree. Historical conclusions still need evidence. The skill does not grant permission to publish family records.
