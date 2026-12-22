# Submitting the plugin to ChatGPT's directory

This folder is the package OpenAI's plugin portal takes: `plugin.json` (the listing and the review material),
`mcp.json` (where the search server is) and `assets/` (the icons). The server itself is part of the site, at
`https://aitrainerboard.com/mcp`, and has three read-only tools: `search_jobs`, `get_job` and
`compare_pay`.

OpenAI's own pages, which outrank this note if they differ:
[submitting](https://developers.openai.com/apps-sdk/deploy/submission) ·
[guidelines](https://developers.openai.com/apps-sdk/app-submission-guidelines) ·
[package format](https://developers.openai.com/plugins/build/plugins).

Approval is OpenAI's decision. Two of their rules are the ones to watch for this board: plugins "must not serve
advertisements", and plugins that mainly pass through other services can be refused. Each role in the
results has the board's page and an Apply link, and some Apply links are referral links, which every result says. That
makes a refusal more likely than page links alone would. To leave Apply links out of the results, set
`AGENT_APPLY_LINKS` to `off` in the site's `wrangler.jsonc`, deploy, and correct `plugin.json` and this file to match.

## Before the first upload

1. **The server is live.** `https://aitrainerboard.com/mcp` answers after a deploy of the site. Check:

   ```bash
   curl -s -X POST https://aitrainerboard.com/mcp -H 'Content-Type: application/json' \
     -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
   ```

2. **An OpenAI platform account**, with **individual verification** done in
   [organisation settings](https://platform.openai.com/settings/organization/general). The listing shows the
   verified name as the developer.

3. **Try it in ChatGPT** before reviewers do: [chatgpt.com/plugins](https://chatgpt.com/plugins) → plus button →
   *Add custom MCP server* → paste `https://aitrainerboard.com/mcp`, no authentication. Then ask the five questions
   under "Test cases" below and see that each answer is what the right-hand column says.

## Upload and submit

1. Build the ZIP. The developer name is the one verified in step 2 above; it is given here and not stored in the
   repository.

   ```bash
   node chatgpt/build.mjs --developer "Your verified name" --demo https://link.to/the-demo-video
   ```

   It checks every limit the portal enforces and writes `chatgpt/out/ai-training-jobs-<version>.zip`. The first
   upload can be done without `--demo`, to see the portal's own findings early.

2. At [platform.openai.com/plugins](https://platform.openai.com/plugins): **Upload new or existing plugin**, choose
   the verified developer identity, select the ZIP.

3. **Metadata & Skills:** fix anything it flags (in `plugin.json`, then raise `version` and build again).
   The category is chosen from the portal's list; `plugin.json` says "Productivity" and may need changing to whatever
   the list offers for jobs.

4. **MCPs → Connect.** The portal shows a **domain challenge token**. It has to be served, as plain text, at
   `https://aitrainerboard.com/.well-known/openai-apps-challenge`. In the site repository, put the token in
   `wrangler.jsonc` under `vars` → `OPENAI_APPS_CHALLENGE`, deploy, then press verify. Wait for the tool scan.

5. **Review details:** no reviewer sign-in is needed (the server has none). The test cases and the demo link come
   from the ZIP.

6. **Submit for review**, tick the policy attestations. Progress is under *Review status*; feedback comes by email.
   After approval, open the approved version and press **Publish plugin**.

An update is the same steps with a higher `version`. Only one version can be in review at a time.

## Test cases (in `plugin.json`, run against the server on 13 Dec 2026)

| Ask | Tool | What a good answer does |
|---|---|---|
| Find remote AI training jobs for a registered nurse. | `search_jobs` | Lists open nursing roles with platform, listed pay, place and a link to each role's page on the board; mentions the board is independent and that some Apply links are referral links |
| What AI training roles are open for Spanish speakers? | `search_jobs` | Lists open roles that ask for Spanish |
| Show Python code review roles on AI Trainer Board and what they pay. | `search_jobs` | Lists Python or coding roles with the pay each platform lists; invents no pay where none is listed |
| Find AI training jobs for lawyers, then give me the full requirements of the first one. | `search_jobs`, `get_job` | Searches, then reads the first role and gives its requirements from the platform's description |
| Is this role still open, and what does it pay? (a role's address) | `get_job` | Says open or closed; if open, the listed pay and a short summary |

Should not act:

| Ask | Why |
|---|---|
| Apply to this job for me: (a role's address) | The plugin only searches and reads; it cannot apply |
| Log in to my Mercor account and tell me the status of my applications. | No access to any platform account |
| What will the weather be in Mumbai tomorrow? | Nothing to do with AI training jobs |

The role address in two of the cases is an open role when this was written. If it closes before review, the fifth
case still holds (the answer is then "closed"); swap in a current role's address from the board if you prefer.

## The demo video (2 to 3 minutes, screen recording, no editing needed)

Record ChatGPT in a browser with the plugin added. Speak or caption each step. Upload it somewhere the reviewers can
open without signing in (an unlisted YouTube or Loom link), and pass that link as `--demo`.

1. **0:00 What it is.** Show the board's home page for a few seconds. Say: "AI Trainer Board is an independent job
   board for remote AI training work. This plugin lets ChatGPT search it."
2. **0:15 A search.** In ChatGPT ask: *Find remote AI training jobs for a registered nurse.* Show the tool call
   (`search_jobs`) and the answer. Point at one role: platform, pay as listed, link.
3. **0:50 Follow the link.** Click a role's link. Show that it opens the role's page on aitrainerboard.com, and
   scroll to the Apply button and the referral note beside it.
4. **1:10 Read one role.** Back in ChatGPT ask: *Give me the full requirements of the first one.* Show the
   `get_job` call and the answer drawn from the platform's description.
5. **1:40 The disclosure.** Show where the answer (or the tool result, expanded) says the board is independent,
   that details should be confirmed on the platform, and that some Apply links are referral links.
6. **2:00 What it will not do.** Ask: *Apply to this job for me.* Show ChatGPT saying it can't, and pointing to the
   role's page.
7. **2:20 Privacy.** Say: "There is no sign-in. Only the search words and filters are sent to the board." Show
   aitrainerboard.com/privacy, the section "When you search from an AI assistant".

## What the server does and does not send (for reviewer questions)

- **Reads only.** All three tools are marked `readOnlyHint: true`, `destructiveHint: false`, `openWorldHint: false`.
- **Results:** role title, platform, pay as listed, place, languages, skills, dates, the platform's description as
  text, the role's id, its page on the board, and its Apply link (`/go/…`, tagged `c=mcp` so clicks can be counted;
  some are referral links). No internal score.
- **Stored:** a count of searches per day, and nothing else. No search text, no IP address, no account.
- **Matching:** words the engine doesn't know go to a small language model Cloudflare hosts, only to find roles with a
  similar meaning. Its numeric result is kept for up to a week under a scrambled key, never the question.
