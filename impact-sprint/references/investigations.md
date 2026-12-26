# Ten investigations

Use these as independent investigations or together. In a full sprint, screen each area, then deepen the most valuable leads. When explicitly asked for an exhaustive pass, keep a coverage ledger and resume point for every unfinished set.

## 1. Agent history retention

Inventory the coding agents and profiles actually in use on the authorised machines. Check effective settings, overrides, automatic clean-up, storage limits and the oldest available timestamps using metadata first. Separate missing records from confirmed expiry. Compare each with a six-month target, preserving longer retention and respecting stricter privacy requirements. Verify version-specific support before proposing a setting. Report unsupported or unreachable clients. If changes are authorised, preserve prior values, modify only the relevant setting, verify it took effect and explain how to restore it. A new setting cannot recover lost sessions.

## 2. Compute capacity

Start here before increasing fan-out. Correlate slow or failed agent tasks with CPU saturation, peak resident memory, swapping, build duplication, disk contention, worker queues and process limits. Without historical metrics, reproduce a representative task locally. Compare one worker with modest concurrency, tracking completed tasks per minute, peak memory and errors. Try shared read-only caches, incremental builds, narrower dependency graphs and bounded worker pools. Verify cold starts and isolation across parallel checkouts. Use **COMPUTE WINS** for proposed changes.

## 3. Tool latency

Group authorised tool events by operation and project, using timestamps and outcomes without retaining arguments or private content. Compare call volume, median, tail where supported, retries, queue time and time actually blocking progress. Union overlapping waits on the same critical path. Rank by cumulative avoidable delay. Look for an order-of-magnitude gain through batching, scoped searches, indexed lookups or incremental checks. Replay the same task and compare result completeness, freshness, failure messages and total time. Use **TOOL CALL WINS**.

## 4. Runtime performance

Trace a real journey from startup through rendering, network, storage, database and background work. Follow measurements such as time to usable state, frames missed, allocations, bytes and round trips. Split investigations by subsystem. Seek a tenfold improvement in an expensive step and quantify its share of total latency before investing. Try large accounts, limited devices, cold caches, throttled connections, disconnects and retries as applicable. Verify output equivalence, invalidation, recovery and peak resources. After a win, profile again from a different angle. Use **10WH (10x Win Hunt)**.

## 5. Agent failure evaluations

Cluster recurring failures in permitted project history by observable mistake and contributing condition. Count independent tasks, excluding repeated retries. Turn representative failures into minimal, sanitised, editable fixtures in the project's existing evaluation setup. Recreate the initial files, user task, accessible project instructions, relevant tool responses, skill versions and runtime settings. Use only configuration the user controls. Stub side effects. Keep private data, hidden instructions and original conversations out of fixtures.

Define an outcome check and a forbidden side effect for each case. Replay against the unchanged setup to confirm the same failure. Mark non-reproductions separately. Change one tool, skill or instruction at a time, then compare repeated pass counts, latency and cost on both the original cases and unseen variants. Retain a passing control. Use the requested installed client and account route when available, including Claude Code if chosen. Report simulated results separately and never silently switch to a paid API.

## 6. Redundant code and misleading tests

This investigation produces a report first. Build a short catalogue from relevant examples, including public examples if available without sending project data. Look for pass-through abstractions, tautologies, obsolete compatibility paths, unreachable branches, redundant commentary and duplicated logic. For a complete audit enumerate first-party source and test files and read each in full. Track exclusions, unread portions and counts. Sampling cannot establish full coverage.

Challenge every finding. Check configuration, scripts, reflection, generated entry points, plugins, public APIs and downstream consumers. Treat uncertain compatibility as a reason to keep code. Group by cause, union overlapping line ranges per file, and report unique candidate lines, evidence, risk, counterarguments and any real defects separately. Leave removals for a subsequent authorised change.

## 7. Operating cost and user wait

Trace expensive operations to volume and marginal cost. Inspect permitted provider usage and invoices. Flag missing periods or rates early and continue with query counts, bytes, retries or job minutes. Investigate repeated reads, over-fetching, unbounded payloads, idle jobs, log volume and missing or ineffective caches. Challenge each idea before building. Check for transferred expense, isolation errors, stale data and increased tail latency. Compare like-for-like output and cost per successful operation.

Keep each accepted change independently reviewable. After the obvious work, make a fresh pass focused on reducing database round trips. Check consecutive rounds for diminishing returns. For any authorised merges, recheck scope, CI, review and risk at the current revision. Report estimates separately from observed bills.

## 8. Issue and pull request triage

Paginate all open items, deduplicate PRs appearing as issues and record the cutoff, totals and missing pages. Batch reads, cache by revision and respect rate limits. Read complete discussions and relevant diffs. Compare with current code, recent changes and previous resolutions. Protect items with maintainer activity in the preceding seven days. If roles or activity cannot be verified, hold the item.

Separate actionable, fixed, duplicate, superseded, out-of-scope and uncertain items. Link proof, retain useful context and explain the cost of closing. Age, size and silence alone are weak evidence. If the code meets its current contract but someone needs different behaviour, retain the request as an enhancement unless an explicit scope decision rules it out. Before closing, show totals, 20 examples or all if fewer, including borderline cases, and three proposed comments or one per candidate if fewer. Obtain approval for the concrete set. Immediately before each authorised closure, recheck state, discussion, maintainer activity and head revision. Skip changed items. Give a brief reason, disclose automation and invite reopening. Verify outcomes and end with the most important items still open.

## 9. Test value and reliability

Measure full-suite time, CI elapsed time and unexplained failure rate. For a deep pass aim for ten isolated full runs on the same revision with controlled settings, recording seeds, failures and durations. Respect budget and report the actual denominator. Examine the last 30 days of available PR failures and local agent runs. Protect tests that caught real defects and unique contracts even if they rarely fail. Distinguish infrastructure faults from test instability.

Classify the remaining tests as keep, simplify or removal candidate. Look for assertions that always pass, framework-only behaviour, checks fully enforced by types and obsolete absence checks. In a disposable copy introduce a plausible defect and confirm the remaining suite detects it. Preserve boundary and regression coverage. Prefer a stronger, faster replacement when uncertain. Group authorised changes into one reviewable test patch. Repeat the baseline and trace the CI critical path if wall time barely moves.

## 10. CI throughput and spend

Map queueing, setup, dependencies, jobs, artefacts and the longest dependency chain across representative runs. Separate feedback time from total billed runner time. Target a twofold improvement and explore fourfold where realistic. Compare sharding by duration, eliminating repeated setup, cache keys, parallel stages and safe cancellation. Preserve required checks, supported platforms, release outputs and isolation between trusted and untrusted builds. Test cache misses and invalidation.

Where useful compare public multi-platform workflows such as [T3 Code](https://github.com/pingdotgg/t3code) and model runner alternatives such as Blacksmith or Depot using current terms. Do not switch providers as part of a benchmark. For each **CI Win**, lead with elapsed time before and after, percentage reduction, projected 30-day hours and cost, assumptions and risk. Use actual run frequency by workflow and runner class. Validate remote claims against real runs when authorised. Otherwise label the projection and specify the remaining check.
