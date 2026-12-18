# Proposed implementation framework

How I would take my two projects (Interview Guide Builder, HR Email Generator) into a real company. This is a proposed approach, not a deployment I have run.

## Step 1: start with the tool the company already has

- A custom GPT, a Gemini Gem or a Claude Project, on the company's approved paid plan.
- The 5 steps go in the instructions, the 4 or 5 inputs are asked at the start, and the guide ends with the self-check.
- Share it with one team of recruiters for a month and collect their feedback.

## Step 2: automate only if it pays off

- A tool such as Make, Zapier or n8n can read a field from the ATS when a hire is confirmed, ask an AI model for a draft with the real name, role and start date, and send the draft to HR for approval.
- This depends on the ATS offering a connector or an API, so I check that first.
- A human approves every message before it is sent.

## Guardrails before any real data

- Approved company accounts only, with the vendor's no-training settings. No personal accounts.
- Ask the DPO about personal data, and about informing candidates when AI supports recruitment.
- In France, check whether the works council (CSE) must be informed, depending on the use.
- Start with synthetic data, or data with names removed (which is not the same as anonymised). Interview guides and drafts stay on the green and amber side of my [traffic light](risk-checklist.md).
- No AI decision on hiring, pay, promotion or discipline.

## How I would measure it

- Time to prepare an interview guide or an onboarding email, before and after.
- Share of guides and drafts that need major rewriting.
- Feedback from recruiters and hiring managers.
