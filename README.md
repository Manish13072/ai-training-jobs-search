# AI training jobs: a job search for your AI assistant

Ask your assistant for remote AI training, data annotation and model evaluation work, and it searches
[AI Trainer Board](https://aitrainerboard.com), a job board that lists open roles from about ten platforms
(Mercor, Turing, micro1, Outlier, AfterQuery and others) in one place.

This repository holds two things that work together or apart:

- **A skill** (`skills/ai-training-jobs`) that teaches an assistant how to search the board well and report honestly:
  several short searches, listed pay only, closed roles left out, a link to each role.
- **The board's search connector** (an MCP server at `https://search.aitrainerboard.com/mcp`), which gives the
  assistant a search tool. It is free and needs no account or key.

Neither part is tied to one assistant. The connector is a standard MCP server, and the skill follows the open
[Agent Skills](https://agentskills.io) format.

## Works with

| Assistant | Search connector | Skill |
|---|---|---|
| ChatGPT | Yes | No standalone skill upload is documented |
| Codex (CLI, IDE extension, ChatGPT desktop app) | Yes | Yes |
| Claude (web and desktop) | Yes | Yes |
| Claude Code | Yes | Yes |
| GitHub Copilot (VS Code and CLI) | Yes | Yes |
| Cursor, Gemini CLI, Antigravity and other tools that read Agent Skills | Where the tool takes a remote MCP server | Yes |

The connector alone is enough to search. The skill makes the answers more careful. Add either, or both.

## Install the search connector

The address is the same everywhere:

```
https://search.aitrainerboard.com/mcp
```

| Assistant | How |
|---|---|
| ChatGPT | Open chatgpt.com/plugins, press the plus button, choose Add custom MCP server and paste the address. Availability depends on your plan and workspace. |
| Codex | `codex mcp add aitrainerboard --url https://search.aitrainerboard.com/mcp` |
| Claude (web and desktop) | Customize → Connectors → Add → Add custom connector. Paste the address, choose "No sign-in", then Add. |
| Claude Code | `claude mcp add --transport http aitrainerboard https://search.aitrainerboard.com/mcp` |
| VS Code (GitHub Copilot) | Run "MCP: Add Server" from the Command Palette, choose HTTP and paste the address. |
| Anything else | Paste the address wherever the tool takes a remote (HTTP) MCP server. No sign-in is needed. |

## Install the skill

**One command for most coding assistants**, using the GitHub CLI (2.90 or later; `gh skill` is in preview):

```sh
gh skill install Manish13072/ai-training-jobs-search ai-training-jobs --agent codex --scope user
```

Change `--agent` to your tool: `codex`, `github-copilot`, `claude-code`, `cursor`, `gemini-cli`, `antigravity` and
about forty others (`gh skill install --help` lists them). Leave out `--scope user` to add it to the current project
only.

**By hand:** copy the `skills/ai-training-jobs` folder into your tool's skills folder. `~/.agents/skills/` is read by
Codex, GitHub Copilot, Gemini CLI and Cursor; Claude Code reads `~/.claude/skills/`. The scripts need only Python 3.

**Claude (web and desktop):** download `ai-training-jobs.zip` from the latest release, then Customize → Skills → + →
Create skill → Upload a skill. Skills need code execution switched on in Settings → Capabilities.

## Both at once, in Claude Code

This repository is also a Claude Code plugin, which adds the skill and the connector together:

```sh
claude plugin marketplace add Manish13072/ai-training-jobs-search
claude plugin install ai-training-jobs@aitrainerboard
```

## Use

Tell the assistant who you are and ask:

- "I have a physics PhD and live in India. Which AI training jobs could I do remotely?"
- "My sister is a registered nurse in the US. Which platforms have reviewer roles for her?"
- "What AI data work is open for Hindi speakers, and what does it pay?"

You get a table of roles with the platform, the listed pay, who each is for, and a link to the role.

## Good to know

- **Freshness.** The search works from a copy of the site refreshed about once a day. A role that closed recently can
  still come up, and one posted today may not appear yet. Each role's page says whether it is still open.
- **It matches by meaning.** For exact filters (pay above a figure, posted this week, open to your country) use
  [the jobs page](https://aitrainerboard.com/jobs).
- **Pay is as listed.** It is what the platform advertises, not what you will earn.
- **Referral links.** Some Apply links on AI Trainer Board are referral links: the site may earn a reward if you are
  hired through one, at no cost to you.
- **Independent.** AI Trainer Board is not affiliated with, or acting for, any platform it lists. Applications and
  hiring happen on the platforms.
- **Privacy.** Your assistant sends search words to the board's search service, which runs on Cloudflare. Keep names
  and other personal details out of them. [Privacy policy](https://aitrainerboard.com/privacy).
- **Limits.** The search is rate limited and shared. The skill keeps to a handful of searches per request.

## For developers

```sh
# matching pages as Markdown
curl "https://aitrainerboard.com/.well-known/search?q=physics+phd"

# matching pages as JSON
python3 skills/ai-training-jobs/scripts/search.py "physics phd" --max 10 --json

# one page of the board as plain text, with whether the role has closed
python3 skills/ai-training-jobs/scripts/page.py /professions/physicists
```

Send a User-Agent that names your client: the default one of Python's built-in urllib is refused.

## Licence

MIT. The licence covers this repository's files. The job listings belong to the platforms that posted them.
