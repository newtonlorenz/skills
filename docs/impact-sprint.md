[← All skills](../README.md#catalogue)

![Impact Sprint. Turn spare tokens into measured fixes.](media/impact-sprint-banner.png)

**What would you fix if you had two hours of spare agent time?** Point Impact Sprint at one project or several. It checks where time and money go, tries to disprove promising fixes and ranks the results by benefit and risk.

[Read the instructions](../impact-sprint/SKILL.md) · [See the ten investigations](../impact-sprint/references/investigations.md) · [Run the example](../examples/lookup.py)

## Get started

Run one command in the project you want to improve, or [install manually](../README.md#install).

```sh
# Codex
npx skills add newtonlorenz/skills --skill impact-sprint -a codex

# Claude Code
npx skills add newtonlorenz/skills --skill impact-sprint -a claude-code
```

**Start with a report** if you want to review the evidence before anything changes.

```text
$impact-sprint audit only. Which tests are slowing down CI?
Check what they've caught recently before suggesting any cuts.
```

**Try a local fix** when the agent can edit your working copy. Here’s the Claude Code version.

```text
/impact-sprint ../api ../web ../worker
Spend up to two hours on slow requests. Fix the best low-risk opportunity.
Measure end-to-end latency and memory before and after. Keep it local.
```

**Run the full sprint** with `$impact-sprint` or `/impact-sprint`. It checks all ten areas for relevance, then follows the strongest evidence. A plain invocation allows reversible local edits. Public actions, spending and destructive changes require specific permission. Use client limits for a hard budget.

## What a fix looks like

In a disposable catalogue project, a report scanned the same 4,000 rows for each of 4,000 requested IDs. A single index avoided millions of comparisons. The catch was that a normal dictionary comprehension would silently keep the **last** title for duplicate IDs. The original code returned the **first**. The fix used `setdefault` and kept the simple scan for a single request.

| Synthetic workload | Repeated scan | Build index once |
| --- | ---: | ---: |
| Median time per batch | 60.918 ms | 0.166 ms |
| Range over ten runs | 60.441–61.638 ms | 0.153–0.174 ms |
| Peak traced allocations | 32.7 KiB | 216.1 KiB |

The faster version used about **183 KiB more memory**. For a small, infrequent report the simpler implementation may still be preferable.

Reproduce this example from the repository root with `python3 examples/lookup.py`. The [standalone script](../examples/lookup.py) compares both implementations on 1,000 seeded cases, then alternates the order of timed batches after a warm-up. It measures allocations separately. These local Python 3.15.3 results cover one synthetic workload. Your timings will vary.

## Where to point it next

| If you notice… | Ask it to investigate… |
| --- | --- |
| Agent runs keep hitting the same problem | History retention and reproducible failure evaluations |
| Parallel work makes everything slower | CPU and memory pressure, and time blocked on tools |
| Slow screens or rising bills | Runtime bottlenecks and cost per successful operation |
| A growing maintenance backlog | Redundant code, open issues and pull requests |
| Long waits for green builds | Test value and the CI critical path |

A useful report separates verified changes from forecasts, shows gaps in coverage and leaves enough evidence to repeat the checks. [Share your own result](https://github.com/newtonlorenz/skills/issues/new?template=result.yml) or [get the graphics](share.md).

Inspired by [Theo’s ten prompts](https://x.com/theo/status/2136193752117252340).
