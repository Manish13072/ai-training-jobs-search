---
name: ai-trainer-jobs
description: Search open AI training, data annotation and model evaluation jobs (remote expert and generalist work listed by platforms such as Mercor, Turing, micro1, Outlier and AfterQuery) through AI Trainer Board's live search, and present the best matches with listed pay and links. Use this whenever someone asks about finding AI trainer, AI tutor, RLHF, data labeling or LLM evaluation work, remote side income training AI models, which platforms are hiring for their field or language, or what such roles pay, even if they never name the site.
license: MIT
---

# AI trainer jobs

Find open AI training roles for someone by searching AI Trainer Board (aitrainerboard.com), an independent job board that
lists remote AI training, evaluation and annotation roles from about ten platforms in one place. Hiring happens on the
platforms; the board only lists the roles.

The search matches by meaning and works from a copy of the site that is refreshed about once a day. Both facts shape
everything below: you get good matches for a field, language or profession, but no exact filters, and a role that
closed recently can still come back.

## How to search

Use the first of these that is available to you:

1. **The board's MCP tool.** If a `search` tool from the AI Trainer Board server is connected (its description says it
   searches AI trainer jobs on AI Trainer Board), call it with a `query`.
2. **The bundled script.** `python3 scripts/search.py "physics phd" --max 10` (the path is relative to this skill's
   folder). It prints each matching page's title, address, one-line summary and match score, and marks pages whose
   stored copy says the role has closed. The "matched text" it shows is only the passage that matched, often a list
   of similar roles, so add `--json` or open the page when you need the role's own requirements.
3. **A plain web request.** Fetch `https://aitrainerboard.com/.well-known/search?q=physics+phd` and read the Markdown it
   returns.

Write queries the way the listings describe themselves: a field ("physics", "tax law"), a language ("Hindi"), a
profession ("registered nurse") or a kind of work ("audio transcription", "code review"). Two to four words works best.
Long sentences and exact conditions ("over $80 an hour", "posted this week", "open to Kenya") do not filter anything;
they only blur the match.

Run two to four different searches for one person, for example their field, their language, and the kind of work they
want, then merge what comes back. One search rarely covers someone's options. Stop there: the service is rate limited
and shared, so a handful of searches per request is the right amount.

Keep personal details out of queries. Search words go to the board's search service, so send "pediatric nurse
Spanish", not a name, an email address or pasted resume text.

## Reading what comes back

Results are pages of the board, of two kinds:

- **Job pages** (`/jobs/...`): one role, with what the listing asks for and, when the platform states it, the pay.
- **Listing pages** (`/languages/hindi`, `/professions/nurses`, `/platforms/mercor`, `/categories/coding`): every open
  role of one kind, with counts and listed pay. These are worth linking as "see all of them".

Apply the person's exact conditions yourself by reading the text: country or region eligibility, required degree or
experience, pay, language. Many roles are open only to people in certain countries, and the listing says which. If the
text does not say, tell the person it does not say rather than guessing.

**Closed roles.** Drop any result whose text says "This role has closed". For the few roles you are about to
recommend, fetch the role's page and check that it does not say that: the stored copy can lag behind the site by a day
or more, and sending someone to a dead listing wastes their time. If you cannot fetch pages, say the list may include
roles that have just closed.

**Pay.** Quote pay only as the listing states it, and call it "listed pay". It is what the platform advertises, not
what someone will earn: hours, projects and assessments decide that. Where no pay appears, write "not listed". Never
estimate one.

## What to give the person

Lead with the roles, as a short table when there are three or more:

| Role | Platform | Listed pay | Who it is for | Link |
|---|---|---|---|---|

- **Link** to the role's page on aitrainerboard.com. That page shows whether the role is still open and carries the
  Apply button.
- **Who it is for**: the listing's own requirements in a few words (degree, language, country).
- After the table, say in a sentence or two which roles fit this person best and why, using what they told you about
  themselves. If you know nothing about them, ask for their field, languages and country before searching, or search
  broadly and say what would narrow it.
- If nothing fits, say so and point to the closest listing page, or to the filters at https://aitrainerboard.com/jobs.

Close with these two points, briefly and once, because they are true and the person should know them before applying:

- Details can change, so confirm the pay, location rules and requirements on the platform's own listing.
- Some Apply links on AI Trainer Board are referral links: the site may earn a reward if someone is hired through one,
  at no cost to the applicant.

## What this cannot do

It cannot apply for anyone, check an application's status, or say who will be hired. It does not know a platform's
current pay beyond what a listing states. For exact filtering by pay, date or country, send the person to
https://aitrainerboard.com/jobs, and for matching against a full resume, to https://aitrainerboard.com/resume-match,
where the resume is read in the browser and never uploaded.
