# guided-free-creation: Guided Creation Workflow

Use Guided Mode when the user wants to confirm key business and creative decisions for a product video. Guided Mode passes the product brief, requirement decisions, visual direction, shot mapping, and final storyboard to the user for approval. The agent handles video engineering details. Autonomous Mode does not read this file and does not use these stage checkpoints.

## Contents

- Product Brief and Safe Asset Pre-Check
- Requirement-to-Execution Table
- Visual Direction and Styleframe
- Feature-to-Shot Mapping
- Gallery Shot Name Resolution
- Storyboard Approval and Production Release

## 1. Product Brief

Inspect the project in read-only mode first. Do not write video code, modify project files, or capture or export sensitive content. Check tech stack, entry points, startup commands, page routes, main components, and interactive states. Also inspect APIs, page copy, CSS visual tokens, external dependencies, and data risks. Determine which features can appear clearly through real page states.

Output a product brief table drafted by the agent first. Give a judgment or proposed option and supporting evidence on every row. Do not pass blank fields to the user to complete from scratch.

```text
Current stage: Product Understanding

| Item | Agent Assessment or Recommendation | Evidence |
|---|---|---|
| Project positioning |  |  |
| Target users |  |  |
| Video purpose |  |  |
| Core value propositions |  |  |
| Required features to show |  |  |
| Available pages / states |  |  |
| Hero value proposition |  |  |
| Target duration / aspect ratio / language |  |  |
| Music / voiceover |  |  |
| Data compliance policy |  |  |
| Visual cues |  |  |

Needs confirmation:
1. List only items that cannot be confirmed from the project or user description.
2. For items that support a recommendation but need user approval, write "Recommended option + evidence" first, then ask here.
```

Rules for completing the brief:

- When README, source code, routes, page states, copy, or computed styles confirm an item, fill judgment and evidence directly. Do not ask again.
- When an item needs user approval, propose a dynamic option with evidence and list the decision choices.
- If current materials lack enough evidence, write "Cannot determine from current materials". List that item under the questions below.
- Ask only 1-3 high-impact questions per round. Do not show a "Confidence" field.
- Derive every proposal from the current project or page. Do not use canned default answers.

After the user confirms the brief, run a **temporary safe asset pre-check** under the agreed data policy. Capture only the few screenshots or tokens needed to build the styleframe. Do not capture element cutouts, bulk exports, or final assets yet. Keep public demo data only after the product brief explicitly confirms it. Replace, anonymize, or freeze customer, personal, internal, secret, live, or sensitive data first. Do not ask again for information already given clearly.

## 2. Requirement-to-Execution Table

Record confirmed user requirements, project evidence, and agent execution choices in one traceable table. This is not a rigid "audience -> style" rule table. Document evidence from the current project and user materials on every row. The agent may propose approaches that differ from common templates.

```text
Current stage: Requirements to Production Decisions

| Confirmed Requirement | Project / User Evidence | Affected Execution Scope | Agent Recommendation | Needs Confirmation |
|---|---|---|---|---|
| Video purpose |  | Narrative structure, info density, CTA |  |  |
| Target audience and context |  | Scenes, language, pacing, feature priority |  |  |
| Core value and required features |  | Page states, shots, copy |  |  |
| Duration / aspect ratio / language |  | Shot count, caption density, framing |  |  |
| Music / voiceover |  | Pacing, holds, SFX headroom |  |  |
| Data compliance policy |  | Capture, mock data, redaction, final review |  |  |
| Visual direction |  | Tokens, materials, transition tone |  |  |
```

Include only items that affect this video. Keep open items under "Needs Confirmation" and ask only 1-3 items total per round. Do not ask again about confirmed items. Visual direction, shot mapping, storyboard, asset capture, sound design, and final review must all trace back to this table. Save it inside the design spec.

## 3. Visual Direction

Extract fonts, color palette, corner radius, information density, lighting, and motion character from pages, source code, or computed styles. Confirm visual direction in two rounds:

1. Present up to 3 written visual directions generated from the current project. State each name, one-sentence visual thesis, 3-5 keywords, typography/color/material, camera motion character, fit reasons, and trade-offs. Include Ink Press as a candidate only when the product truly fits paper, editorial, or narrative styling. Do not add it solely because it exists in the repository.
2. The user shortlists 1-2 directions or authorizes the agent to choose. Build a pure HTML/CSS styleframe comparison page for the shortlisted directions. Show 2-3 static `1920x1080` frames per direction (brand opening, core feature, outro) using real product assets or tokens. Do not write Remotion code or render full video.
3. Capture comparison screenshots with Playwright or Puppeteer to show typography, color palette, materials, composition, lighting, and density side by side. Enter feature-to-shot mapping only after the user confirms the final direction.

Styleframes confirm static visual language only. They cannot prove easing, camera speed, or pacing alone. Evaluate those using motion tokens and Gallery sample videos. If text and sample videos cannot resolve a motion difference, build a short motion test. You may skip styleframe comparison and log the reason in four cases. Skip when strict brand rules, a clear reference video, direct Ink Press selection, or full user delegation exist.

## 4. Feature-to-Shot Mapping

List product features first, then scan frontmatter in `references/shots/` for purpose, energy, suggested duration, and limits. Recommend a primary shot and a backup shot for each required feature:

| Feature | Primary Shot | Backup Shot | What the Visual Must Communicate | Required Page State |
|---|---|---|---|---|

The user may accept, replace, delete, or delegate choices to the agent. After mapping is confirmed, read the selected cards in full. Locate exact demo source code via "Reference Implementation". If no card fits, you may write custom motion code, but state the custom scope and risk. Do not recommend styles marked "Reference only: custom implementation required" in the Gallery by default. Allow custom coding only when the user names that style explicitly, and record the risk in the design spec.

This mapping table is not a complete storyboard. Do not start coding right after the user confirms the mapping. It fixes only which shot grammar each feature uses. Next, expand shot order, duration, page states, specific actions, assets, captions, transitions, and sound in Section 6.

## 5. Gallery Shot Name Resolution

The Gallery (https://vincentwei1021.github.io/video-shotcraft/) is only a browsing interface for sample videos. Shot definitions and source code live inside this repository. Users do not need to describe animations. They only copy and provide the shot name.

When you receive shot names, follow these steps in order:

1. Read `gallery/api/library.json`. Validate `card-name` against `cards[].name` and `style-key` against that card's `styles[].key`. Do not guess instead of checking the index.
2. Use `source` from the index to locate and read `references/shots/*.md` in full.
3. Resolve the variant to its exact demo TSX file using the card's "Reference Implementation" path. If the doc lists a directory only, read its files and match by exports, comments, and semantics.
4. Resolve `styles[].media.url` in the index to the reference sample. If `gallery/media/` lacks the MP4 locally, run `gallery/fetch-media.sh` or use the matching online Gallery URL. Record the card name, `style-key`, card doc path, exact demo TSX path, and reference sample in the design spec.
5. If the card needs shared components, read and copy matching files from `assets/lib/`.
6. Keep the tuned easing, duration ratios, mask timing, and "Known Pitfalls / Critical Constraints" parameters from the demo code.
7. Replace only target product screenshots, layout coordinates, copy, brand tokens, and required framing parameters.

Gallery copies appear in two forms:

```text
spotlight-hero-card
shot-transitions · whip-pan
```

- Card name only: use the card's default variant. If variants differ strongly, recommend one variant based on adjacent shots and product tone. Explain why, and ask the user to confirm when needed.
- `card-name · style-key`: use the exact variant named by the user. Read its source code and do not switch variants without permission.
- Name missing from index: report no match and list the closest real card names in the repository. Never invent a shot from memory.
- Index marks "Reference only: custom implementation required": do not recommend it proactively. If the user names it explicitly, state that no reusable source exists. Build from recipe parameters and the reference sample, and log the coding risk in the design spec.
- Index marks "Dynamic preview unavailable": read and build from exact source code. Do not claim parity with a sample video.

Never rewrite an approximate animation from the card name alone. The shot card defines semantics, while demo source code holds the parameter truth. Once the user picks multiple shots, map them to product features and build the full storyboard.

## 6. Storyboard Approval

Combine confirmed features and shots into a storyboard with at least these columns:

```text
| # | Time / Frame | Feature Info | Shot Card | Main Motion | Asset Source | Captions / SFX |
```

Verify that each shot teaches one main motion idea. Check that the wordmark holds >=1s and batch animations rest >=0.5s. Remove duplicate taglines and avoid repeating the same hero motion technique. After the user confirms the storyboard and final design spec, both form the **production release**. Do not reopen confirmed business or creative questions. Resolve only open build items. Run final full asset capture only now (full-page 2x screenshots, element cutouts, `layout.json`). Convert the approved storyboard into a frame timeline. Then continue from `pipeline.md` Stage 4 (capture), Stage 5 (build), Stage 6 (sound), and Stage 7 (review).

Save all confirmed artifacts in a stable design spec as the `final-review.md` baseline. You may also pass them in full at handoff. Include the brief, requirement table, direction, tokens, styleframe or skip reason, shot mapping, cards, variants, storyboard, and data policy. Never force the independent reviewer to guess user approvals from scattered chat history.

## Defaults and Skip Rules

Even when the user authorizes the agent to decide everything, derive choices dynamically from product content. Generate visual direction from visual tokens, and select shots from core features and page states. Recommend duration, aspect ratio, and language from channel, feature count, and reading density. Pick music from brand energy and pacing. Use `30-38s` and `1920x1080` as a fallback only when both project and prompt lack clues. Set the data policy by project risk. Keep public demo data, and replace customer, personal, or internal data with synthetic or anonymized content. Submit the storyboard before the first full render unless the user explicitly asks to skip intermediate artifacts.

## Per-Round Reply Format

```text
Current stage:
Confirmed:
Needs confirmation this round:
Deliverable after confirmation:
```
