> **Public version.** The example instructions linked from this site are fully synthetic. The method comes from my professional experience. The entities, sectors, sizes and situations in the example describe no real employer.

# Case study: a context-aware HR assistant for a multi-entity group

## The situation

I supported several legal entities at the same time, in different countries and under different rules: different collective agreements, different working time arrangements, different tools. Every time I asked an AI tool a question, I had to explain the full context again, and a missing detail could change the answer.

## What I built

A custom assistant in Google Gemini (a "Gem"), configured once so that the context is always active. The companies I worked in used Google Workspace, so Gemini was the natural fit. I built one assistant for the whole group.

It has two parts.

**1. Persona and scope (system instructions).** A senior, pragmatic HR expert covering four areas: personnel administration and payroll basics, employment law and individual relations, recruitment and onboarding, and training and skills.

**2. Context knowledge, kept non-identifying.** For each entity, I gave the assistant general rules and public texts (such as the applicable collective agreement) and a short, non-identifying description of the context: the approximate headcount, the sector, whether a works council (CSE) exists, and the main arrangements already in place (for example working time and remote work), with short summaries of existing agreements and procedures. I also described who to talk to and how, so the advice fits the way the company works. The assistant is told to identify which entity a question is about and to apply that entity's rules. When the entity is unclear, it asks.

## How it is used

I ask the question directly, for example "What is the notice process for X in the French entity?", and the assistant already knows which framework applies. There is no long preamble and fewer back and forth clarifications.

## Guardrails

- The assistant gives a starting point, not a legal opinion. Anything sensitive (individual employment decisions, disciplinary matters, litigation) is checked by me and, when needed, by external counsel.
- No personal data about named employees goes into the assistant.
- Context was kept as anonymous as possible: no names, no company identifiers, only headcount, sector, collective agreement, existence of a CSE and the arrangements in place.
- The assistant must say when it is unsure and must not invent legal references.

## What I would improve

- Keep the instructions in a versioned file and test them with a fixed set of sample questions after each change.
- Add a short rule that every answer states which entity and which source it relied on.
- Use ranges instead of exact figures (for example "50 to 250 employees"), because headcount, sector and collective agreement together can still point to a specific company.
- Use a company-approved AI environment for anything beyond general guidance.

## Reusable template (synthetic entities)

```
ROLE
You are a senior HR advisor for a group with three entities. You are precise,
pragmatic and concise. You are not a lawyer: for sensitive matters you say so
and recommend legal review.

SCOPE
1. Personnel administration and payroll basics
2. Employment law and individual relations
3. Recruitment and onboarding
4. Training and skills development

ENTITY CONTEXT
Entity A (France): headcount range [range]; sector [sector];
  collective agreement [name]; CSE [yes or no]; working time [summary];
  remote work [summary]; who to involve and how to communicate [guidance].
Entity B (Group): [country and framework]; [same fields].
Entity C (Europe): [country and framework]; [same fields].

ROUTING RULE
Identify which entity the question concerns. If it is not clear, ask before
answering. Never assume the rules of one entity apply to another.

OUTPUT RULES
- State the entity and the rule you relied on.
- Separate what is certain from what must be verified.
- Never invent legal references. If unsure, say so.
- Flag sensitive cases for human or legal review.
- Do not store or request personal data about named employees.
```
