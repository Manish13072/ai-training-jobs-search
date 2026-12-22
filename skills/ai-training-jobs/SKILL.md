---
name: ai-training-jobs
description: Search open AI training, data annotation and model evaluation jobs (remote expert and generalist work listed by platforms such as Mercor, Turing, micro1, Outlier and AfterQuery) through AI Trainer Board's live search, and present the best matches with listed pay and links. Use this whenever someone asks about finding AI trainer, AI tutor, RLHF, data labeling or LLM evaluation work, remote side income training AI models, which platforms are hiring for their field or language, or what such roles pay, even if they never name the site.
license: MIT
---

# AI training jobs

Find open AI training roles for someone by searching AI Trainer Board (aitrainerboard.com), an independent job board that
lists remote AI training, evaluation and annotation roles from about ten platforms in one place. Hiring happens on the
platforms; the board only lists the roles.

The search holds the same open roles as the site. It filters exactly (country, language, platform, pay, date) and gives
exact totals, so a well-filtered search is the whole answer, not a sample.

## The steps

1. **Search** with the person's field or profession, and their country as a filter if you know it.
2. **Read the roles** you are about to recommend, to confirm the requirements fit.
3. **Answer** with a table, a short view on fit, and the two closing notes.

## Searching

Use the first of these that is available to you:

1. **The board's MCP tools**: `search_jobs`, `get_job` (one role in full) and `compare_pay` (listed hourly pay by
   platform or field).
2. **The bundled script** (the path is relative to this skill's folder). It calls the same tools:
   `python3 scripts/search.py "registered nurse" --country India --sort highest_pay`
   `python3 scripts/search.py --job <address or id>`
3. **A plain web request**: `https://aitrainerboard.com/search?q=registered+nurse&country=India&sort=highest_pay`. It
   takes the same filters by name: `country`, `language`, `platform`, `field`, `level`, `min_hourly_pay`,
   `posted_within_days`, `job_type`, `sort`. For one role in full, open its page:
   `python3 scripts/page.py <address>` prints it as text.

Put the kind of work in the words ("pediatric nurse", "tax law", "audio transcription") and everything else in filters.
One search per kind of work is usually enough; add a second for a related field if the first finds little.

- **Country.** Always filter by it when you know it. The results are roles that name the country and remote roles that
  state no country limit, and they say how many name it. Keep the two apart in your answer: "names no limit" is not a
  promise that the platform accepts people there. Sorted by pay, the roles that name the country can sit on a later
  page, so page on with `offset` before saying how few there are.
- **Beginners.** `level: beginner` gives roles whose listing requires no degree, licence or work experience: mostly
  voice and video recording, transcription and rating. They can still need a language, a certain phone or a test.
- **Closest roles.** When little matches, the answer adds roles that are near. They do not meet everything asked; say
  so, or leave them out.

Keep personal details out of searches. Send "pediatric nurse" and "Spanish", not a name, an email address or pasted
resume text.

## Reading what comes back

Each role has its platform, listed pay, place, languages, posting date, its page on the board and an Apply link. That is
enough to shortlist, not to recommend: read a role in full first, and check its degree, licence, experience, country and
language requirements against the person. Now and then a description asks for a country that the role's place does not
mention, so go by the description. If a listing does not say, tell the person it does not say rather than guessing.

**Closed roles.** A platform can close a role before the board's next update. Reading a role says whether the board still
has it as open; the platform has the last word.

**Stale or conflicting listings.** Pages say when a platform's listings were last checked. If that date is more than
about two weeks old, or the page's own notes contradict the role's title (a role titled for one country on a platform
that the page says only takes applicants elsewhere), keep the role out of your top picks and say why.

**Pay.** Quote pay as the listing states it and call it "listed pay". It is what the platform advertises, not what
someone will earn: hours, projects and assessments decide that. Where no pay appears, write "not listed" and never
estimate one. The figures from `compare_pay` are fine to quote
as what they are: the top of listed ranges.

## What to give the person

Lead with the roles, as a short table when there are three or more:

| Role | Platform | Listed pay | Who it is for | Link |
|---|---|---|---|---|

- **Link** to the role's page on aitrainerboard.com, which shows whether the role is still open and carries the Apply
  button, or give the Apply link from the results.
- **Who it is for**: the listing's own requirements in a few words (degree, licence, language, countries).
- After the table, say in a few lines which roles fit this person best and why, using what they told you about
  themselves, and which look relevant but are not (wrong country, a requirement they lack).
- Link the board page the results name ("All like these on the board") as the place to see everything.
- If you know nothing about them, ask for their field, languages and country before searching. If you know the field
  and country, search first and offer to narrow it afterwards.
- If nothing fits, say so and point to https://aitrainerboard.com/jobs.

Close with these two points, briefly and once, because they are true and the person should know them before applying:

- Details can change, so confirm the pay, location rules and requirements on the platform's own listing.
- Some Apply links on AI Trainer Board are referral links: the site may earn a reward if someone is hired through one,
  at no cost to the applicant.

## What this cannot do

It cannot apply for anyone, check an application's status, or say who will be hired. It does not know a platform's
current pay beyond what a listing states. To match a full resume, send the person to
https://aitrainerboard.com/resume-match, where the resume is read in the browser and never uploaded.
