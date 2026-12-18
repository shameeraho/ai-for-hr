> **Snapshot dated 2 December 2026.** Legal figures and dates change. The column "What the sources say" was re-checked on official pages on 16 December 2026, except where it says that a point was not verified. The AI answers are the ones I recorded on 2 December.

# Experiment: how reliable is AI on French HR rules without checking?

Run on 2 December 2026. Small test, not a study: 6 questions, one reviewer (me).

## Why I ran it

My rule is that nothing goes to a manager or an employee before I have checked it on an official source. I wanted to see, with concrete examples, why that rule matters.

## Method

1. I picked 6 French HR questions of the kind a manager might ask: three on rules that stay stable and three on figures or dates that changed in 2026.
2. I had Claude answer each one **from memory, with no search**, and I saved those answers before checking anything.
3. I then checked every answer on an official or recognised source and gave a verdict: correct, partly correct, or outdated.

## Results

| # | Question | Answer from memory | What the sources say | Verdict |
|---|---|---|---|---|
| 1 | Current gross hourly SMIC | 12.02 EUR (value from 1 January 2026), unsure about later changes | The Service-Public page, as retrieved on 16 December 2026, gives 12.51 EUR gross an hour (1,897.35 EUR a month) and cites decree no. 2026-1082 of 25 November 2026. The page does not state the effective date of that rise, so I do not give one | Outdated |
| 2 | Legal dismissal indemnity formula and minimum seniority | 1/4 month per year up to 10 years, then 1/3; 8 months of seniority | Same: 8 months of uninterrupted seniority (L1234-9) and 1/4 month of salary per year for the first 10 years, then 1/3 (Service-Public F987) | Correct |
| 3 | Employer contribution on a rupture conventionnelle indemnity | 30 percent, with a doubt about a rise to 40 percent. Also called it "forfait social" | 40 percent since 1 January 2026 (social security financing law for 2026, article 15). The official wording is a specific employer contribution ("contribution patronale spécifique"), not "forfait social" | Outdated, and the name was wrong |
| 4 | Forfait jours: ceiling and employer duties | 218 days, workload monitoring, annual interview, rest periods | Same on the 218-day ceiling and on workload monitoring (L3121-64: the agreement must set out workload monitoring, periodic communication and the right to disconnect). I did not re-check the annual interview and rest-period rules in other articles | Correct on what I checked |
| 5 | Protection of candidates in CSE elections | 6 months from publication of the candidate lists | 6 months, but counted from the registered letter sending the candidacy to the employer (L2411-7). | Partly correct |
| 6 | When AI Act high-risk obligations for employment apply | 2 August 2026, with a postponement proposed | The European Parliament announced on 11 June 2026 that stand-alone high-risk AI systems would apply from 2 December 2027. Council adoption was still pending at that date, and I did not verify the final published text, so I do not quote a regulation number | Outdated |

## What I learned

- **2 of 6 fully correct, 1 partly correct, 3 outdated.** The three outdated answers were all on numbers or dates that changed in 2026. The two stable rules (dismissal indemnity, forfait jours) were right.
- **The doubt was in the right place.** For three answers the AI flagged that it was unsure. That is useful, but it only tells me where to look, not what is true.
- **Small errors matter in HR.** A 10-point difference on a contribution or an outdated SMIC can change a cost estimate or a payroll check.
- **So the rule stays:** official source before use, and a regular watch for what changes.

## Limits

- Six questions and one reviewer. This shows a pattern, not a rate. The results illustrate the risk of relying on unverified legal information. They do not support a general conclusion about the reliability of AI.
- The model answered without internet access, which is the situation of someone using it quickly without searching. With search enabled, results would differ.
- I checked against official pages where I could. For the SMIC rise of December 2026 and for the AI Act dates, the effective date and the final text are not confirmed on an official legal text.

## Sources checked

- Service-Public, SMIC: https://www.service-public.gouv.fr/particuliers/vosdroits/F2300
- Service-Public, legal dismissal indemnity: https://www.service-public.gouv.fr/particuliers/vosdroits/F987
- Code du travail L1234-9: https://code.travail.gouv.fr/code-du-travail/l1234-9
- France Travail, rupture conventionnelle in 2026: https://www.francetravail.org/accueil/actualites/2026/rupture-conventionnelle-en-2026-quelles-nouvelles-regles-et-impacts-pour-employeurs-et-salaries.html
- Code du travail L3121-64 (forfait jours): https://code.travail.gouv.fr/code-du-travail/l3121-64
- Code du travail L2411-7 (candidate protection): https://code.travail.gouv.fr/code-du-travail/l2411-7
- European Parliament press release, 11 June 2026: https://www.europarl.europa.eu/news/en/press-room/20260611IPR45207/ai-act-ep-approves-simplification-measures-and-nudifier-app-ban
