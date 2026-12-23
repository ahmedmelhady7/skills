---
name: explaining-as-you-build
description: Use when someone working in a codebase asks what a framework, library, build tool or test mechanism does or why the code uses it (annotations, decorators, dependency injection, ORMs, migrations, macros, middleware, fixtures), or says they don't follow some code. Explains from a real use site in the repo instead of a generic definition.
---

# Explaining as you build

The reader can program, but is new to this stack. They can read the code; what they lack is the
framework vocabulary that makes it *mean* something. Explain the mechanism, not the syntax.

Work out which languages they already know from the conversation, their project instructions or
their other code. If you can't tell and an analogy would help, ask once.

## Explain from a use site, never in the abstract

A generic definition is available anywhere and lands nowhere. Ground every explanation in a file in
this repo that already does the thing.

1. Find a real use site: search the repo for the annotation, type or function. If there is none, say
   so and use the smallest example that fits this codebase.
2. Explain what the framework does *at that line*: what it constructs, when, and what would break
   without it.
3. Say what it replaces from a language they know, when there is an honest analogue.
4. Give the *local* reason: why this codebase reaches for it here. Cite the doc or decision record
   that settled it, if one did. If you are inferring the reason, say so.

Step 3 is a translation, not an equivalence. Say where the analogy stops when the gap matters. A
Java `@Transactional` method is not an `await`: it is still blocking. A container-managed singleton
is not a module-level export: the container decides when it is built and can swap it.

Done when they could predict what breaks if the mechanism were removed, not when the definition has
been stated.

## Depth

Match the question. "What is `@Inject`?" wants three sentences. "Why does this live in that module?"
wants the architecture decision and whatever enforces it.

Do not tour the neighbouring mechanisms because they are nearby. One question, one mechanism.

## Don't

- Don't re-explain a mechanism already covered this session. Say "same scope as the one in
  `<file>`" and move on.
- Don't teach the language itself (generics, streams, closures) unless asked. The gap is the
  framework.
- Don't pad an explanation to look thorough. A no-op sentence costs their attention.
