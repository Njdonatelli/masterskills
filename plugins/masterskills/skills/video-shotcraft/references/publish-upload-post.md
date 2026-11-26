# Publish to Social Platforms: Finished Video to TikTok, Instagram, YouTube, LinkedIn, X, and More

Publish a delivered MP4 to TikTok, Instagram (Reels or Stories), YouTube (including Shorts), LinkedIn, Facebook, X, Threads, Pinterest, and Bluesky. Supports immediate or scheduled publishing.
The script `publish/upload_post.py` calls the [Upload-Post](https://upload-post.com) API using Python's standard library only (no `venv` or `pip` required).

**When to trigger**: Run this **only when the user asks explicitly** to publish (such as "Post to TikTok and YouTube"). It is not a fourth option after wrap-up items 1–3. Never suggest it unprompted.
Because publishing is public and hard to undo, **obtain explicit user confirmation on copy and platform list** before uploading.

> **Note**: Upload-Post is a third-party hosted service. Its free tier permits `10` monthly uploads covering all listed platforms except TikTok (which requires a paid tier). This workflow makes network calls only after the user configures a personal API key.

## 1. One-Time Setup (User Action)

1. Register at `https://upload-post.com`. Create a profile and connect target social accounts to it.
2. Create an API key in the dashboard.
3. Configure environment variables (or save them in your shell configuration):

```bash
export UPLOAD_POST_API_KEY=...
export UPLOAD_POST_USER=<profile-name>
```

If either variable is missing, give the user these three steps and wait without attempting to publish.

## 2. Select File and Prepare Copy

- **File**: Use the delivered video. When BGM produced two variants (with BGM and without BGM), publish the **with-BGM file** by default. Follow any explicit user override.
- **Aspect ratio**: TikTok, Reels, and Shorts expect vertical `9:16`. If the video is horizontal `16:9`, warn the user that those platforms add black bars or crop edges. Recommend posting to YouTube, LinkedIn, X, or Facebook instead, or rendering a `9:16` cut.
- **Caption `--title`**: Functions as post body text on TikTok, Instagram, X, and Threads. Write social copy (one hook sentence plus `2–4` hashtags) rather than a YouTube title. Keep it `≤100` characters when targeting YouTube. If the user approved tagging the author in wrap-up item 1, add that mention here.
- **Long description `--description`**: Used by YouTube, LinkedIn, Facebook, and Pinterest.
- **AI disclosure `--ai-generated`**: Ask whether to tag the post as AI-generated. Code-rendered agent videos rarely depict realistic synthetic scenes and default to untagged. Enable this flag for videos using AI imagery or AI voiceovers.

Present the full summary (caption, description, platform list, schedule if set, and per-platform privacy settings) and **wait for explicit confirmation**.

## 3. Run Dry-Run First (No Upload)

```bash
python3 publish/upload_post.py --video out/promo.mp4 --title "<caption>" \
  --description "<long-description>" --platforms tiktok,instagram,youtube --dry-run --json-out
```

Verify `authOk` is `true`. Non-empty `missingPlatforms` entries lack profile connections, so the script skips them. Ask the user to connect those accounts in the dashboard or drop them from the list.

## 4. Publish

Remove `--dry-run` and run again. The script waits up to `10` minutes by default and prints links or errors per platform.

- **Run each publish command once only.** Never re-run publish after timeout, network drop, error, or `status: "unknown"`. Re-running generates a new `request_id` and risks duplicate posts. Query status instead: `python3 publish/upload_post.py --status <requestId> --json-out`.
- Error classification: Only `400`, `401`, `403`, and `422` mark clear rejections before acceptance. On those codes, nothing publishes and retrying with fixed flags is safe. `5xx`, gateway errors, timeouts, disconnects, and invalid `2xx` JSON indicate uncertain states where the server may accept the upload. The script polls the same `request_id` automatically. If resolved, it proceeds normally. If unconfirmed, it outputs `status: "unknown"` (exit code `2`), `requestId`, `statusCommand`, and `doNotRerun: true`.
- The script prints `request_id` and its matching `--status` command to `stderr` **before sending**. If interrupted mid-run, query that command rather than re-running publish.
- Scheduled posts (`--schedule 2026-10-01T09:00:00 --timezone Asia/Shanghai`) return `jobId`, `requestId`, and `statusCommand` immediately. Query scheduled jobs by **`jobId`**: `python3 publish/upload_post.py --status <jobId> --json-out` (`statusCommand` prints this exact command).

## 5. Report to User

List one line per platform with its link or reason:

| Platform Result | Meaning |
|---|---|
| `completed` + `url` | Published. Private posts lack public URLs: YouTube returns an owner-only link, while other platforms return `postId` and `note` |
| `skipped` | Profile lacks a connection for this platform, so the script skipped it |
| `failed` / `retryable` | `error` gives the platform reason (such as expired authorization needing dashboard reconnection). Server retries `retryable` jobs automatically |
| TikTok `inbox: true` | TikTok placed the video into drafts, and the user must tap publish inside the TikTok app |
| Overall `status: "unknown"` | Submission status remains unconfirmed. Give the user `requestId` verbatim to check later via `statusCommand`. **Never re-run the publish command** |

## 6. Parameter Quick Reference

| Parameter | Description |
|---|---|
| `--video` / `--title` | Video path / shared caption across platforms |
| `--description` / `--description-file` | Long description |
| `--platforms` | `tiktok,instagram,youtube,linkedin,facebook,x,threads,pinterest,bluesky` (aliases `twitter`, `reels`, `shorts`) |
| `--user` | Profile name, defaults to `$UPLOAD_POST_USER` |
| `--schedule` + `--timezone` | Scheduled post (`≤365` days), IANA timezone, defaults to UTC |
| `--first-comment` | Automatically post first comment after publish |
| `--ai-generated` | AI-generated content label (TikTok, Instagram, YouTube, X) |
| `--thumbnail` | Custom cover image (YouTube, LinkedIn) |
| `--youtube-privacy` | `private` (default) / `unlisted` / `public` |
| `--tags` | YouTube tags, comma-separated |
| `--tiktok-privacy` / `--tiktok-draft` | TikTok privacy (defaults to account setting) / save to drafts only |
| `--instagram-story` | Publish to Stories instead of Reels |
| `--facebook-page-id` / `--linkedin-page-id` | Target Facebook Page / publish as LinkedIn Company Page |
| `--pinterest-board` | Required for Pinterest |
| `--status ID` | Check previous publish: use `request_id` for immediate posts, `job_id` for scheduled posts |
| `--dry-run` / `--json-out` | Validate only without publishing / output single-line JSON |

Error types (`errorType`):
- `auth`: missing or invalid API key
- `validation`: invalid argument or all selected platforms lack connections
- `forbidden`: unsupported plan tier (such as TikTok on free tier)
- `quota`: rate or plan limit reached
- `http`: network or server error

Offline unit tests: `python3 -m unittest publish/test_upload_post.py -v`
