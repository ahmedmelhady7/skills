---
name: write-engineering-ticket
description: Turn an incident, bug report, feature request or engineering task into a scoped ticket with evidence and testable acceptance criteria. Draft in Markdown or create an issue in the requested tracker when authorized.
---

# Write an engineering ticket

Write for the engineer who will implement the change and the person who will verify it. Use the destination project's issue template, terminology and required fields when available. Otherwise return ready-to-paste Markdown. The workflow works with Jira, Linear, GitHub Issues or a local draft.

## Define one deliverable

Identify the affected person or system, the trigger, what happens now and the desired result. Trace the relevant flow when source is available. Separate observed evidence, secondhand reports and hypotheses. Redact credentials, personal data and private links unsuitable for the destination.

Keep coupled changes together when they need one acceptance test. If work can ship independently or teams need a staged rollout, suggest linked tickets with the contract, order and owner of each handoff. Avoid creating extra issues beyond the request.

Use impact and urgency to explain a priority suggestion. Leave unsupported counts, deadlines, assignees and tracker fields unset. Ask only for information that materially affects scope or is required to file the issue. Otherwise preserve open questions in the draft.

## Write the draft

Use only the sections that help someone act.

- **Title** — Name the affected workflow and observable failure or outcome. Avoid locking in a speculative fix.
- **Problem and impact** — Give the shortest reproduction, actual and expected results, environment, frequency and affected population where known. For a feature, describe the user's goal and current limitation.
- **Evidence** — Link relevant reports, code or sanitized events. Distinguish confirmed cause from a theory and state what would settle it.
- **Scope** — Name affected components, dependencies, exclusions and any rollout constraints. Offer an implementation option only when evidence supports it.
- **Acceptance criteria** — State conditions and observable outcomes. Include the main case and relevant failure, permission or compatibility cases.
- **Verification** — Map criteria to a focused test, reproduction or measurement. Call out any fixtures or environments needed.

For example, replace “fix duplicate orders” with “When the first write succeeds but the response times out, retrying with the same request key returns the original order and leaves one charge. A new key can still create a second order.” Only include a requirement like this if it matches the intended behavior.

## File only within scope

A draft or review request ends with the text. For an authorized creation, confirm the destination from context, inspect required fields and search for duplicates by symptom and component when access allows. Surface a likely match before creating redundant work. Do not silently update another issue.

If access is missing, return the draft and name the missing action. If a write times out, check for an existing result before retrying. Verify the resulting issue and return its key or URL, outstanding assumptions and any fields that could not be set.
