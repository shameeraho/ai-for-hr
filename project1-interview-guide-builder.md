# Project 1: HR Interview Guide Builder

A no-code AI workflow that turns four inputs (Role, Target Skills, Seniority Level, Duration) into a standardised interview kit, to replace ad-hoc interviewing. Built and completed in the Coursera course "AI Agents and Creator Tools for HR Professionals".

## What it does

I give it a role, the skills to assess, the seniority and the interview length. It returns a guide with a strong-candidate profile, behavioural questions, a scoring grid, a timing plan and a self-check. A recruiter or hiring manager can use it as a first draft and adapt it.

## Inputs (4 text fields)

| Field | Example (fictional) |
|---|---|
| Job | Product Owner, Mobile / User Experience squad |
| Skills to assess | Backlog prioritisation, user stories and acceptance criteria, collaboration with developers and business stakeholders, product data analysis |
| Level | Experienced (3 to 5 years) |
| Interview length | 60 minutes |

## Workflow: 5 chained steps and a display

1. **Success Profile:** defines what good looks like at the target level.
2. **Question Bank:** STAR-format questions with tailored follow-up probes.
3. **Scoring Rubric:** a behavioural 1, 3, 5 anchor scale.
4. **Pacing and Closing:** minutes per section and a draft of the candidate wrap-up.
5. **Self-Check:** the workflow audits its draft against the initial inputs before displaying the final output.

Each step receives the four inputs and the output of the previous steps, so the guide stays consistent from profile to scoring.

## Human review

The guide is a draft. Before use, I check that:

- every question links to a skill I want to assess;
- no question touches protected characteristics (age, family situation, health, origin and so on);
- the timing fits the real agenda;
- the scoring criteria match what the team needs.

See [example-output.md](project1-example-output.md) and [first-run-lessons.md](project1-first-run-lessons.md).
