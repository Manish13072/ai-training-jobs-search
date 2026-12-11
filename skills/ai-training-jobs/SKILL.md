---
name: ai-training-jobs
description: Search open AI training, data annotation and model evaluation jobs (remote expert and generalist work listed by platforms such as Mercor, Turing, micro1, Outlier and AfterQuery) through AI Trainer Board's live search, and present the best matches with listed pay and links. Use this whenever someone asks about finding AI trainer, AI tutor, RLHF, data labeling or LLM evaluation work, remote side income training AI models, which platforms are hiring for their field or language, or what such roles pay, even if they never name the site.
license: MIT
---

# AI training jobs

Find open AI training roles for someone by searching AI Trainer Board (aitrainerboard.com), an independent job board that
lists remote AI training, evaluation and annotation roles from about ten platforms in one place. Hiring happens on the
platforms; the board only lists the roles.

The search matches by meaning and works from a copy of the site that is refreshed about once a day. Both facts shape
everything below: you get good matches for a field, language or profession, but no exact filters, and a role that
closed recently can still come back.

## The steps

1. **Search** two to four ways for the person's field, language and kind of work.
2. **Open the listing page** for their profession, language or country if one came back. It lists every open role of
   that kind, including ones the search missed.
3. **Read the pages** of the roles you are about to recommend, to confirm they are open and to get the full
   requirements.
4. **Answer** with a table, a short view on fit, and the two closing notes.

## Searching

Use the first of these that is available to you:

1. **The board's MCP tool.** If a `search` tool from the AI Trainer Board server is connected (its description says it
   searches AI trainer jobs on AI Trainer Board), call it with a `query`.
2. **The bundled script.** `python3 scripts/search.py "physics phd" --max 10` (paths are relative to this skill's
   folder). It prints each matching page's title, address, one-line summary and match score, and marks pages whose
   stored copy says the role has closed.
3. **A plain web request.** Fetch `https://aitrainerboard.com/.well-known/search?q=physics+phd` and read the Markdown it
   returns.

Write queries the way the listings describe themselves: a field ("physics", "tax law"), a language ("Hindi"), a
profession ("registered nurse") or a kind of work ("audio transcription", "code review"). Two to four words works best.
Exact conditions ("over $80 an hour", "posted this week") do not filter anything; they only blur the match.

Run two to four different searches for one person, then merge what comes back. One search rarely covers someone's
options. Stop there: the search service is rate limited and shared.

Keep personal details out of queries. Search words go to the board's search service, so send "pediatric nurse
Spanish", not a name, an email address or pasted resume text.

## Reading what comes back

Results are pages of the board, of two kinds:

- **Job pages** (`/jobs/...`): one role, with what the listing asks for and, when the platform states it, the pay.
- **Listing pages**: every open role of one kind, with counts and listed pay.
  - `/professions/nurses`, `/languages/hindi`, `/skills/python`, `/categories/coding`, `/platforms/mercor`
  - `/locations/india` and other countries, which also say which platforms take applicants from that country and can
    pay people there. Open this page whenever the person's country matters.

Search results alone are not enough to judge a role, for two reasons:

- **The one-line summary names at most three countries.** A role summarised as "Remote (Australia, Brazil, Canada)"
  may be open to many more, so never rule a role out on location from the summary.
- **The matched text is only the passage that matched**, often a list of similar roles, not the role's requirements.

So read the page before recommending or rejecting a role: `python3 scripts/page.py <address> [<address> ...]` prints a
page as plain text and says whether it carries a closed notice. Several addresses can go in one command. These are
ordinary page loads of the site, not searches, but keep them to the roles and listing pages you will actually use,
about a dozen at most. Without the script, fetch the page yourself.

Apply the person's exact conditions by reading that text: country or region eligibility, required degree or
experience, pay, language. If a page does not say, tell the person it does not say rather than guessing.

**Closed roles.** Drop any role whose page or stored copy says "This role has closed". The stored copy can lag behind
the site by a day or more, and sending someone to a dead listing wastes their time, which is why the page is worth
reading for each role you recommend. If you cannot read pages, say the list may include roles that have just closed.

**Stale or conflicting listings.** Pages say when a platform's listings were last checked. If that date is more than
about two weeks old, or the page's own notes contradict the role's title (a role titled for one country on a platform
that the page says only takes applicants elsewhere), keep the role out of your top picks and say why.

**Pay.** Quote pay as the listing states it and call it "listed pay". It is what the platform advertises, not what
someone will earn: hours, projects and assessments decide that. Where no pay appears, write "not listed" and never
estimate one. The board's own figures from a listing page (such as the median listed pay for a profession) are fine
to quote when you name them as that.

## What to give the person

Lead with the roles, as a short table when there are three or more:

| Role | Platform | Listed pay | Who it is for | Link |
|---|---|---|---|---|

- **Link** to the role's page on aitrainerboard.com. That page shows whether the role is still open and carries the
  Apply button.
- **Who it is for**: the listing's own requirements in a few words (degree, licence, language, countries).
- After the table, say in a few lines which roles fit this person best and why, using what they told you about
  themselves, and which look relevant but are not (wrong country, a requirement they lack).
- Link the listing page for their profession, language or country as the place to see everything.
- If you know nothing about them, ask for their field, languages and country before searching. If you know the field
  and country, search first and offer to narrow it afterwards.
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
