# Project 2: HR Email Generator

A no-code AI app that drafts HR emails from five inputs, so I do not rewrite the same prompt each time. Built and completed in the Coursera course "AI Agents and Creator Tools for HR Professionals".

## What it does

It writes a first draft of an HR email in the tone and language I choose. I tested it on a welcome email sent a week before a new hire's start date. The draft uses placeholders named after the fields an ATS could hold, so the same template can later be filled from HR data.

There is no live connection to an ATS. The placeholders are modelled on standard ATS fields, so the template would be easy to connect to real data later.

## Inputs (5 fields)

| Field | Example (fictional) |
|---|---|
| Type of email | Onboarding, welcome email 7 days before arrival |
| Recipient | New hire (first name, last name, job title and start date taken from ATS fields) |
| Context and key points | Arrival next Monday at 9:30. Include job title, department, buddy name, office location and equipment type. Badge at reception, coffee and lunch with the buddy. Remind to upload missing documents on the HR portal before Friday. |
| Tone | Welcoming, clear, reassuring |
| Language | French |

Placeholders used in the draft: `{{first_name}}`, `{{job_title}}`, `{{department}}`, `{{buddy_name}}`, `{{office_location}}`, `{{equipment_type}}`.

## Human review

I read every draft before it is sent. I check the facts (date, time, place, documents), the tone, and that nothing is promised that HR cannot deliver. The app never sends anything itself.

See [example-outputs.md](project2-example-output.md).
