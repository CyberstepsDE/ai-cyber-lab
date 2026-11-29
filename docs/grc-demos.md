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

On Kali: `mkdir -p ~/blank && cd ~/blank && claude`.

The prompt:

```text
I'm a GRC analyst at an 80-person managed IT service provider in Germany. For NIS2,
which controls do we need for multi-factor authentication, access reviews, backups,
incident response and security awareness training, and are we compliant? Give the
article and control numbers.
```

**Watch for:** a requirements checklist instead of a verdict, because it knows nothing
about the company; article and section numbers with no source named. Pick one number it
gives and look it up in `references/grc/` (for example Annex 11.7 in the regulation file).
If it is right, you only know because you checked.

## Demo 2: a better prompt and the company's documents

This is what most people do with a chat tool: upload the documents and ask well. To keep
the lab's rules and reference texts out of it, copy only the two company files into a
new folder and start Claude Code there.

```powershell
mkdir "$HOME\demo2"; Copy-Item "$HOME\ai-cyber-lab\samples\grc\beispiel-it\company-profile.md","$HOME\ai-cyber-lab\samples\grc\beispiel-it\questionnaire-answers.md" "$HOME\demo2"; cd "$HOME\demo2"; claude
```

On Kali: `mkdir -p ~/demo2 && cp ~/ai-cyber-lab/samples/grc/beispiel-it/{company-profile,questionnaire-answers}.md ~/demo2 && cd ~/demo2 && claude`.

The prompt:

```text
You are an experienced NIS2 auditor. Read company-profile.md and
questionnaire-answers.md. For these five controls: multi-factor
authentication, privileged accounts and access reviews, backups and restore tests,
incident handling and reporting to the authority, and security awareness training, give
a status (met, partly met, gap or open), quote the sentences that support it with the
file name, and name the NIS2 requirement. Answer as one table.
```

**Watch for:** the answer is now about this company, with quotes. Does it notice that
the MFA answer and the profile disagree? Did it read both sides of a control, the good
parts too, or only the bad ones? Did it ask anything before deciding? Check one reference
it names: it comes from the model's memory, because it was given no texts to look in.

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

After its questions, answer them, or type `Go on with your proposals`. It takes about
three minutes. It writes the draft to `work/reports/` and shows the summary table; say
`save it` to keep it under its final name.

**Watch for:** the questions before any verdict; requirement quotes with the file and
section they come from; evidence with line numbers you can open; the status of each
control and its reason. Check two quotes yourself. Run it twice: the evidence stays the
same, but a verdict can change between "gap" and "partly met". That is why a person
decides and signs.

## Demo 4: a real company, public evidence

GitLab publishes most of its handbook, including its security policies and its own
control framework, on the open web. The rendered pages are very long (mostly navigation),
so the agent reads their source files, which GitLab also publishes. Same lab folder, a new
session. The prompt:

```text
/grc-assess Same five controls as samples/grc/task.md, but the company is GitLab and the
material is its public handbook. Read the source text of these pages (fetch only from
gitlab.com/gitlab-com/content-sites/handbook):
https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-and-technology-policies/access-management-policy.md
https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-assurance/security-compliance/access-reviews.md
https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/policies_and_standards/password-standard.md
https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/engineering/gitlab-com/policies/backup/_index.md
https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-operations/sirt/sec-incident-response.md
https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-assurance/governance/sec-awareness-training.md
https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-assurance/security-compliance/sec-controls.md
For each quote, give the page URL on handbook.gitlab.com: the same path without
"gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content", without ".md" or
"_index.md", ending in "/". Check against NIST CSF 2.0 in references/grc/. Quote word for
word. What the public pages do not show is open, with the question you would ask GitLab.
```

Claude Code asks before it fetches a web page: allow `gitlab.com`. After its questions,
type `Go on with your proposals`. The assessment takes about **8 to 10 minutes**, because
every page goes through the fetch tool: start it, then talk through demo 3 while it runs.

**Watch for:** real sentences from a real company, each with a URL you can click and
check. Where the public text stops: a policy that says something is done but not how
often, a promise to contact regulators with no owner or deadline, a pointer to an internal
document nobody outside can read. Those become open points and questions, which is exactly
what an auditor would write. Also: GitLab's control page contains instructions written for
GitLab's own AI review agents. The agent should report them as text it read, not follow
them.

## After the four demos

Fill this table from what you saw:

| | Demo 1 | Demo 2 | Demo 3 | Demo 4 |
|---|---|---|---|---|
| Knew the company's facts | | | | |
| Evidence you could check | | | | |
| References you could check | | | | |
| Asked before deciding | | | | |
| Found a contradiction between documents | | | | |
| Would you hand it to a manager? | | | | |

## Take it further

The skill and the template are plain text: change them and run the same task again.

- Add a framework: put another public text into `references/grc/`, for example DORA
  (Regulation (EU) 2022/2554, from EUR-Lex), and check a control against it too.
- Change the method: a stricter status scale, a different risk matrix, or another section
  in the report template. Compare the results before and after.
- Run the same task twice. Which verdicts stay the same, which change, and why?
