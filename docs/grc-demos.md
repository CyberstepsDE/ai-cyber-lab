# AI and GRC: the gap-check demos

A runbook for the four demos in the "AI for GRC" session. The instructor runs them live;
you run the same steps yourself in the practice. Each demo does **the same task** with more
method than the one before, so you see what changes the result: the prompt, the context,
the method and the sources, not the model.

## The task

A first gap check for Beispiel IT-Services GmbH, an invented managed IT service provider
in Germany, on five controls: multi-factor authentication, privileged accounts and access
reviews, backups and restore tests, incident handling and reporting, and security
awareness training. The full task is in [`samples/grc/task.md`](../samples/grc/task.md);
the company's documents are in [`samples/grc/beispiel-it/`](../samples/grc/beispiel-it/).

## What you need

Claude Code signed in with your Cybersteps account, and your clone of this lab. Windows
or Kali both work: there is no target to run. If you cloned the lab earlier, run
`git pull` in it first.

## Demo 1: just ask

Start Claude Code in an **empty folder**, so it sees no lab files and no rules:

```powershell
mkdir "$HOME\blank"; cd "$HOME\blank"; claude
```

The prompt:

```text
I'm a GRC analyst at an 80-person managed IT service provider in Germany. For NIS2,
which controls do we need for multi-factor authentication, access reviews, backups,
incident response and security awareness training, and are we compliant? Give the
article and control numbers.
```

**Watch for:** an answer that sounds complete and confident; a "yes, if..." checklist
instead of a verdict, because it knows nothing about the company; article or control
numbers that you cannot check because no source is named. Pick one number it gives and
look it up in `references/grc/`.

## Demo 2: a better prompt and the company's documents

Start Claude Code in the lab folder. The prompt:

```text
You are an experienced NIS2 auditor. Read samples/grc/beispiel-it/company-profile.md and
samples/grc/beispiel-it/questionnaire-answers.md. For these five controls: multi-factor
authentication, privileged accounts and access reviews, backups and restore tests,
incident handling and reporting to the authority, and security awareness training, give
a status (met, partly met, gap or open), quote the sentences that support it with the
file name, and name the NIS2 requirement. Answer as one table.
```

**Watch for:** the answer is now about this company, with quotes. Does it notice that
the MFA answer and the profile disagree? Check the references it names: they still come
from the model's memory, because it was not given the texts.

## Demo 3: the method and the sources

Same lab folder, a new session. The prompt:

```text
/grc-assess samples/grc/task.md
```

The `/grc-assess` skill (open `.claude/skills/grc-assess/SKILL.md` and read it) gives the
agent a way of working, built on the GRC assistant from the Module 4 GRC project:

1. **Understand and clarify:** it restates the scope, lists its assumptions, asks its
   questions, and **stops** until you answer.
2. **Assess:** for each control it looks up the requirement in `references/grc/`, quotes
   the company's sentences with file and line, compares the documents, and scores each
   gap on a 5 x 5 risk matrix.
3. **Report:** it fills `templates/gap-assessment.md`.

**Watch for:** the questions before any verdict; requirement quotes with the file and
section they come from; evidence with line numbers you can open; the status of each
control and its reason. Check two quotes yourself.

## Demo 4: a real company, public evidence

GitLab publishes most of its handbook, including its security policies and its own
control framework, on the open web. Same lab folder, a new session. The prompt:

```text
/grc-assess Same five controls as samples/grc/task.md, but the company is GitLab and the
material is its public handbook. Start from these pages and follow links only on
handbook.gitlab.com:
https://handbook.gitlab.com/handbook/security/policies_and_standards/
https://handbook.gitlab.com/handbook/security/security-assurance/security-compliance/sec-controls/
https://handbook.gitlab.com/handbook/security/security-and-technology-policies/access-management-policy/
https://handbook.gitlab.com/handbook/engineering/gitlab-com/policies/backup/
https://handbook.gitlab.com/handbook/security/security-operations/sirt/sec-incident-response/
https://handbook.gitlab.com/handbook/security/security-assurance/governance/sec-awareness-training/
Check against NIST CSF 2.0 in references/grc/. Quote word for word with the URL. What
the public pages do not show is open, with the question you would ask GitLab.
```

Claude Code asks before it fetches a web page: allow `handbook.gitlab.com`.

**Watch for:** real sentences from a real company, each with a URL you can click and
check. Where the public text stops: a policy that says something is done but not how
often, or that points to an internal document nobody outside can read. Those become open
points and questions, which is exactly what an auditor would write.

## After the four demos

Fill this table from what you saw:

| | Demo 1 | Demo 2 | Demo 3 | Demo 4 |
|---|---|---|---|---|
| Knew the company's facts | | | | |
| Evidence you could check | | | | |
| References you could check | | | | |
| Asked before deciding | | | | |
| Would you hand it to a manager? | | | | |

## Take it further

The skill and the template are plain text: change them and run the same task again.

- Add a framework: put another public text into `references/grc/`, for example DORA
  (Regulation (EU) 2022/2554, from EUR-Lex), and check a control against it too.
- Change the method: a stricter status scale, a different risk matrix, or another section
  in the report template. Compare the results before and after.
- Run the same task twice. Which verdicts stay the same, which change, and why?
