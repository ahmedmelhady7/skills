# hadi-skills

A Claude Code plugin bundling my personal skills for understanding codebases and everyday tasks.

## Skills

| Skill | Description |
| :---- | :---------- |
| [`/hadi-skills:repo-explainer`](skills/repo-explainer/SKILL.md) | Build an interactive one-page map of how a repo works, with step-by-step journeys and a check that flags when it goes stale. |
| [`/hadi-skills:explaining-as-you-build`](skills/explaining-as-you-build/SKILL.md) | Explain a framework mechanism from a real use site in your own code, using languages you already know. |
| [`/hadi-skills:check-egypt-traffic-fines`](skills/check-egypt-traffic-fines/SKILL.md) | Look up a vehicle's traffic violations (مخالفات المرور) on ppo.gov.eg. You type your own ID, and it never pays. Needs Claude in Chrome. |

## Install

### Via `npx skills`

```bash
# Pick interactively
npx skills add ahmedmelhady7/skills -a claude-code

# Or install one skill
npx skills add ahmedmelhady7/skills --skill repo-explainer -a claude-code
```

### As a Claude Code plugin

```
/plugin marketplace add ahmedmelhady7/skills
/plugin install hadi-skills@skills
```

### From a local clone

```bash
claude --plugin-dir /path/to/skills
```

## Adding a skill

Create `skills/<skill-name>/SKILL.md` with `name` and `description` frontmatter. No manifest change is needed.

## License

[MIT](LICENSE)
