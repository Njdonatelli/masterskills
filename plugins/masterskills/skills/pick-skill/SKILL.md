---
name: pick-skill
description: Use when unsure which installed skill fits a task, when several skills look alike, when a skill shows in the session list by name only with no description, or when the user asks which skill to use, says "pick a skill" or "/pick-skill".
---

# Pick Skill

## Overview

The session's skill list drops most descriptions once many skills are installed, so picking from it means guessing by name. `pick_skill.py` reads every installed SKILL.md from disk (personal, claude.ai-synced, desktop plugins, enabled marketplace plugins, project) and ranks them against the task with their full descriptions.

## Steps

1. Run the ranker with the task in the user's words, plus the key nouns (file type, platform, output):

   ```bash
   python ~/.claude/skills/pick-skill/pick_skill.py "write prospecting emails to plumbers"
   ```

2. Judge the top 3 to 5 against the task yourself. The score is a shortlist, not the answer: the right skill is often #2 when a task word (like "scraper") matches a neighbour. When two candidates are close, read both with `--show NAME`.
3. Reply in this shape, then act:
   - **Pick:** the exact invoke name, such as `anthropic-skills:cold-email`.
   - **Why:** one line tying its description to the task.
   - **Runner-up:** only when it was close, with the one difference that decided it.
   - Invoke the pick with the Skill tool, unless the user only asked which skill to use.
4. When nothing fits, say so and do the task directly. When the user wants a skill that is not installed, use `anthropic-skills:find-skills`.

## Rules for the choice

| Situation | Choose |
|---|---|
| A process skill and a domain skill both fit | Process first (`superpowers:brainstorming`, `superpowers:systematic-debugging`), then the domain skill |
| The user named a skill | That skill. Skip the ranker |
| Built-in skills (`artifact-design`, `dataviz`, `code-review`, `simplify`, `loop`, `schedule`, `claude-api`, `update-config`, `run`) | Not on disk, so the ranker cannot see them. Weigh them from the session list |
| A skill's description says "use only when..." | Respect that limit |
| The top hit only routes to another listed skill | Pick the skill it would route to, unless the task needs the router's own checks |
| The pick is not in this session's skill list | It may be disabled; try it, and if the Skill tool refuses, take the runner-up |

## Quick reference

- `pick_skill.py "task"` ranks; `--top N` changes the list length; `--json` for scripts.
- `pick_skill.py --show NAME` prints one full SKILL.md.
- `pick_skill.py --list` prints every indexed skill (about 240).
