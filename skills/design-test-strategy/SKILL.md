---
name: design-test-strategy
description: Design a test strategy for a feature, bug fix or diff. Use when deciding which risks need coverage, which dependencies to mock, or whether existing unit, integration, contract and end-to-end tests would catch a regression.
---

# Design a test strategy

Choose the smallest set of tests that can expose the failures that matter. For a planning request, return a plan. If asked to add tests, use the project's existing runner, fixtures and conventions.

## Start from the behavior

Read the requirement or bug report, the changed path and its callers. Inspect nearby tests and how the runner selects them. If only a description is available, label assumptions and leave commands unspecified until there is evidence for them.

Describe each important scenario as a starting state, action and observable outcome. Include what must remain unchanged on failure. Prioritize data loss, access violations, broken contracts and the reported regression. Distinguish requirements from behavior that happens to exist today.

## Choose where the failure can be seen

Ask what would have to be real for a broken implementation to fail the test. Use the narrowest boundary that retains it.

| Risk | Exercise | Check |
| --- | --- | --- |
| Calculation or state rule | The real rule with controlled inputs, time and randomness | Result or typed error at meaningful boundaries |
| Request handling | The mounted route, parser and relevant middleware | Status, response shape, rejected inputs and absence of unauthorized effects |
| Transaction or query | The service against an isolated instance of the relevant database engine | Persisted state, constraints, rollback and concurrent outcomes |
| Producer and consumer disagreement | Serialized output through a supported reader or versioned contract | Compatibility, including omitted fields and errors |
| Broken user journey | The smallest connected flow that crosses the suspect boundary | User-visible result and any durable side effect |

Use fakes or stubs for dependencies outside the behavior under test. A fake payment gateway can simulate a timeout but cannot prove the provider accepts a request. A stubbed identity can test a permission rule but cannot prove token validation works. Identify what the test leaves unproven.

## Turn risks into cases

For each priority risk, give the setup, action, assertion, test location and whether to reuse, extend or add coverage. Name the defect the assertion would catch. Avoid repeating the same cases at every layer.

For a last-seat race, start two independent transactions against the same remaining seat. Coordinate their attempts with a barrier instead of timing sleeps. Check that exactly one reservation commits, the other caller receives the expected conflict and inventory ends at zero. A separate fast test can cover the sold-out message.

## Check that the tests discriminate

For a regression, show that the case fails on the faulty behavior and passes after the fix when feasible. Use an isolated baseline or a controlled test fixture. Preserve unrelated edits and never target shared production data. Confirm the intended tests actually ran and that a failure came from the relevant assertion.

List the focused test command first when known, then any wider checks justified by shared code or deployment risk. Separate suggested checks from executed results and call out the highest remaining uncertainty.
