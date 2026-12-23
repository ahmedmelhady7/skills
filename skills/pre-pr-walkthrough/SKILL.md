---
name: pre-pr-walkthrough
description: Walk the author through their implementation before opening a pull request, including a draft, or explain a local diff on request. For an independent assessment of someone else's PR, use a review workflow.
---

# Pre-PR walkthrough

Explain the change in chat so the author can judge what will ship. Do this before opening the PR. Respect requests to skip, shorten or pause. If the author has already seen the walkthrough, cover only the new changes and gaps.

## Establish what will ship

Identify the intended outcome, target branch and proposed head. Use the merge base to isolate the branch's changes. Check staged, unstaged and relevant untracked files separately. Say which work is local only, unrelated, or missing from the proposed PR. For a stack, distinguish this layer from the changes it inherits.

With a pasted patch, describe the visible scope and state what you cannot verify. Do not invent a base branch or assume all local work belongs in the PR.

## Follow one example

Pick an input that makes the difference visible. Trace it in both versions, following the caller through the decision to the result a user or another system sees. Include hidden effects such as writes, queued work and retries when they change the outcome.

For a small change, a few sentences may suffice. For a larger one, organize the explanation around these questions.

- **What changes?** Show the same example before and after, including a failure path if relevant. Use a table or small diagram when it makes the sequence clearer.
- **Why here?** Point to the deciding lines. Explain the constraint that drove the choice, a plausible alternative and what remains outside the change.
- **What proves it?** Connect behavior to a test or reproduction. Separate observed results, inferred behavior and unrun checks. Verify the baseline before calling a failure pre-existing.
- **Where should I look?** Give a short reading order using repository-relative paths. Group supporting files, tests and generated outputs by responsibility. Highlight compatibility concerns and remaining risks.

For example, if a request times out after a successful write, trace the retry all the way to the second write or reused result. A new retry loop alone says little about duplicate orders.

## Respect the handoff

A walkthrough alone authorizes no commit, push or PR. If publication was requested, follow the user's pause instructions and repository rules. Preserve the target and draft status. If the diff changes materially before publication, explain the delta first. Keep local paths, secrets and unrelated work out of the PR.
