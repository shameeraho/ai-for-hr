# Case study: an automated weekly watch on collective agreements and HR law

## The situation

In France, the rules that matter most to an HR partner change all the time and in many places: collective agreement wage grids, new agreements and extensions, bills going through Parliament, Cour de cassation rulings, and AI and data rules. Checking all of that by hand every week takes hours, and missing one change (a minimum wage grid falling below the legal minimum wage, a new case on working-time rules) can mean a payroll error or a wrong answer to a manager.

## What I built

A weekly watch that runs by itself in Claude, every Tuesday morning (Paris time). It is a scheduled task with a detailed written brief, and each edition is saved in a Claude Project so the next one can build on the last.

**What it covers, in priority order:**

1. The Syntec collective agreement (IDCC 1486): salary minimums, working time and forfait jours, health, equality, remote work, extensions.
2. The metallurgy collective agreement (IDCC 3248): minimum wage grids, negotiations, amendments.
3. Collective agreements relevant to fintech: financial companies (IDCC 478) and banking (IDCC 2120).
4. French labour law texts: laws, decrees, the minimum wage, the social security ceiling, social security financing bills, termination payments, leave, works councils (CSE) and redundancy rules.
5. Case law: Cour de cassation social chamber rulings published in the bulletin, with a focus on forfait jours, harassment, dismissal, redeployment, protected employees and equal pay.
6. HR and AI: the EU AI Act, employee data protection, pay transparency and key labour market figures.

## How the brief is written (what makes it reliable)

- **Official sources first:** Légifrance, the Journal officiel, the Cour de cassation and government sites, then recognised legal publishers and law firms, then the press.
- **No invention:** it must never make up a date, a case number, an amount or a link.
- **Adopted versus proposed:** every item says whether it is in force, published, or only under discussion.
- **No filler:** if a topic is quiet that week, it says so in one line.
- **No repeats:** before searching, it reads the previous editions and only reports what is new or what changed.
- **A fixed format:** the five most important points first, then one section per topic. Each item says what changes, from when, for whom, its status and, in one sentence, what it means for an HR partner, with a source link. It ends with the key dates for the next 30 days.

## What an edition looks like

A real example is here: [sample edition of 2 December 2026](sample-edition-2026-12-02.md). The structure is:

1. The five points that matter this week, one sentence each.
2. Syntec, metallurgy, financial companies and banking: what changed, if anything.
3. Labour law texts: what is in force, what is still a bill.
4. Case law: rulings of the week and what they mean in practice.
5. HR and AI.
6. Dates to watch in the next 30 days.
7. One or two current topics I can mention in a conversation to show I am up to date.

## The rule that matters most

**The watch gives me leads and a first summary, not legal advice.** Before I use or communicate anything, I check it on the official source. A change that affects payroll or a person goes to the payroll provider or legal counsel first.

## A real correction, made on day one

When I rechecked the launch edition against sources, I found that the watch had presented the 2027 social security ceiling as fixed by an order dated 18 November. In fact the amount had only been announced, and the order was not yet published. I corrected it, removed the items I could not confirm, and added a reliability rule to the brief: nothing is presented as published or in force without seeing the official publication, estimates are labelled as estimates, and each edition ends with a count of confirmed and unconfirmed points. This is exactly why I check the official source before using anything.

## What it changes

- A few minutes to read instead of hours of searching.
- I see weekly changes in the agreements I work with, for example wage grids compared with the legal minimum wage.
- Better preparation for conversations with managers, payroll and legal counsel.

The watch started in December 2026, so I do not claim measured results or time saved yet.

## Guardrails

- Public information only. No personal data about employees is involved.
- Official sources for anything I act on.
- A human (me) reads every edition before it is used.
- The brief tells the tool to say when it cannot confirm something, instead of guessing.

## What I would improve

- Add a column showing which entity or collective agreement each item applies to in a company with several.
- Keep a dated list of the sources checked for each edition.
- Review the first months of editions to see which sections I actually use, and remove the rest.
