---
name: gemini-app-skill-upload
description: "Upload local skill folders to Gemini App"
---

# Upload a skill to the Gemini App

> **TLDR;ELI5:** Like moving house with a small car: load the most important box first, then make several short trips instead of one overloaded one.

Gemini accepts only PDF, CSV, PY, TXT and MD files. Big bundles fail on save with error 1013 (a server timeout), so upload SKILL.md first, then add the other files in small batches.

## 1. Stage

```powershell
python C:\Users\nicol\.claude\skills\gemini-app-skill-upload\scripts\stage_for_gemini.py <skill-folder>
```

The script copies accepted files and wraps every other text file as `<name>.md` (in a code fence), writing to `C:\Users\nicol\.gemini\antigravity\scratch\gemini-upload\<skill>`. It prints files over 300 KB and the batches for "Add files", 10 or fewer each. Check that the SKILL.md frontmatter `name` is kebab-case, 64 characters or fewer, and that the description is 1,024 characters or fewer.

## 2. Create the skill with a small core

- Send a `browser` subagent to gemini.google.com/customize/skills: Create → Upload → click **folder**.
- The picker is a native Windows dialog. Drive it with `windows-mcp`: `Snapshot` (use_ui_tree=false, use_vision=true; the UI tree times out), then `Type` the full folder path into the Folder box with press_enter, then click **Upload**, then **Upload** again on Chrome's "Upload N files?" prompt.
- If the save fails with 1013, have the browser agent remove the non-core attachments (scripts, agents, data) **one at a time, checking the list**, then click Create. SKILL.md plus the reference docs saved fine for impeccable (46 files).

## 3. Add the rest in batches

Do this on the skill's edit page (More options → Edit manually). For each batch:

1. Click **Add files**, then the **files** link.
2. In the picker's File name box, type the folder path and press Enter, then type the batch's quoted names (`"a.md" "b.md"`) and press Enter.
3. Click **Upload**, then **Save**. Wait about 35 s and confirm the button reads **Saved**. The first Save often fails, so click it once more before you call the batch failed.

## Gotchas

- **`upload_file` is blocked:** chrome-devtools refuses paths outside workspace roots. Use the native picker instead; never work around the check.
- **Whole-bundle ceiling:** each save re-processes the entire skill on the server. Past about 1.2 MB total (impeccable: 68 files), any addition fails with 1013 (gRPC 13, about 25 s), even a 275 KB file. Splitting doesn't help, so remove files instead.
- **Low-value files:** dense data such as base36 indexes or minified JS uses the most budget and helps Gemini least. Gemini can't run scripts, so drop those first.
- **Hidden error:** the page shows no error text. To diagnose, have the browser agent read the network response for the `SMuXte` rpc.
- **Discard:** to throw away a failed unsaved batch, remove the attachment and reload the page.
- **Coordinates:** screenshot coordinates must be multiplied by the scale `windows-mcp` reports (1.4778 on this PC).

## Done when

The skill appears under Installed and its edit page reads **Saved**. Report the saved file count and every file left out, with the reason.
