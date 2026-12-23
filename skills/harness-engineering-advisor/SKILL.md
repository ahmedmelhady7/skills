---
name: harness-engineering-advisor
description: Audit or design a repository's verification harness for coding agents. Use when asked to improve local checks, align them with CI, catch false passes or make failures actionable for agents. For choosing test cases for one feature, focus on test design instead.
---

# Harness engineering advisor

Answer a practical question. After an agent changes this repository, how can it tell whether the change is safe, locate a failure and repeat the check? For an assessment, return recommendations. Change scripts or automation only when requested.

## Trace a check from start to finish

Pick a representative change in the requested area. Read the local instructions, build definitions, task scripts and CI jobs that apply to it. Follow wrappers to the underlying tools and follow the result back to the status a reviewer sees. In a workspace with several packages, include a change to a shared dependency if it can affect selection.

For each important check, capture the working directory, exact invocation, prerequisites, selected files or suites, trigger, time limit and evidence of success or failure. Cite the defining file or run. Distinguish configured behavior from an observed run. Label suggested commands and budgets as proposals.

Look for gaps that can mislead an agent.

- Can a selector match zero tests, skip a dependent package or reuse stale output and still pass?
- Can a wrapper, log formatter or later cleanup step hide a nonzero exit?
- Do local and CI runs use the same inputs, versions and services? Which checks genuinely need hosted infrastructure?
- Can a fresh checkout reproduce a failure without interactive prompts, shared mutable state or production credentials?

## Design the shortest useful feedback loop

Reuse the repository's existing commands where possible. Put quick, deterministic checks near the edit. Keep the checks that protect integration boundaries on the merge path. Schedule expensive diagnostics separately only if doing so leaves required protections intact. Use measured timings or the user's constraints to justify the split.

Specify how an agent can distinguish a failing assertion, missing prerequisite, timeout and skipped check. Prefer native structured reports. A useful summary includes the check, outcome, failing location, actionable diagnostic, rerun command and a link to sanitized details. Preserve the underlying exit status even if report generation fails.

## Prove the recommendation

Rank gaps by the failures they hide and the cost of fixing them. For each priority item, give the evidence, smallest change, where it belongs and an observable acceptance check. Start with the highest-risk gap.

For example, if a test command pipes output to a formatter, verify that a failing test still fails the outer job even when formatting succeeds. When implementation is in scope, use a disposable fixture or isolated copy for the failure case. Confirm the clean case passes, the broken case fails for the intended reason and a rerun after correction passes. Leave user work and shared services intact.

Report what you actually ran, what remains unverified and how to reproduce it. A local run cannot establish that a hosted merge rule is enforced.
