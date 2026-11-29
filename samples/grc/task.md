# The task: a gap check on five controls

> Practice task for the "AI for GRC" session. The company is invented; see
> `beispiel-it/README.md`.

## The situation

You are a junior GRC analyst. Beispiel IT-Services GmbH, a managed IT service provider in
Germany with 80 employees, wants to know where it stands before it plans its security work
for 2027. For this exercise it is an important entity under NIS2, and Commission
Implementing Regulation (EU) 2024/2690 applies to it as a managed service provider.

The head of IT filled in a readiness questionnaire. Your manager asks for a first gap
check on five controls, from the documents you have, before anyone talks to the company
again.

## The five controls

1. **Multi-factor authentication (MFA)**
2. **Privileged accounts and access reviews**
3. **Backups and restore tests**
4. **Incident handling, registration with the authority, and reporting to it**
5. **Security awareness and training, including management**

## What to deliver for each control

- **Status:** met, partly met, gap, or open (the documents do not let you decide).
- **Evidence:** the sentences that support the status, quoted word for word, with the file
  and line where they are.
- **Requirement:** which requirement you checked against, and where its text is.
- **What is missing,** and one recommendation.
- **Follow-up questions** for the company where the documents are not enough.

## The material

| File | What it is |
|---|---|
| `beispiel-it/company-profile.md` | What the company does, its IT, its people, recent events |
| `beispiel-it/questionnaire.md` | The readiness questionnaire: 24 questions with their references |
| `beispiel-it/questionnaire-answers.md` | The same questions, answered by the head of IT on 30 September 2026 |

The requirements you check against are public texts in `references/grc/`: the NIS2
Directive, Implementing Regulation 2024/2690 and the NIST Cybersecurity Framework 2.0.
