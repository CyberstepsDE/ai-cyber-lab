# AI and GRC: the gap-check demos

A step-by-step runbook for the four demos in the "AI for GRC" session. The instructor runs
them live and students follow along; in the practice you run them yourself. Everything you
need is on this page: no other preparation.

All four demos do **the same task**, each with more method than the one before, so you
see what changes the result: the prompt, the context, the method and the sources, not the
model.

## At a glance

| Demo | What changes | Where you run it | What you type |
|---|---|---|---|
| 1 | Nothing: just ask | an empty folder `blank` | one prompt |
| 2 | A better prompt plus the company's documents | a folder `demo2` with two company files | one prompt |
| 3 | A method and the reference texts | the lab folder `ai-cyber-lab` | `/grc-assess samples/grc/task.md`, then `Go on with your proposals` |
| 4 | A real company's public evidence | the lab folder `ai-cyber-lab` | `/grc-assess samples/grc/task-gitlab.md`, then `Go on with your proposals` |

**Instructors:** run them in this order. Demos 3 and 4 take a few minutes each: start
the run first, then explain what the agent is doing while it works.

## The task

A first gap check for **Beispiel IT-Services GmbH**, an invented managed IT service
provider in Germany with 80 employees. The head of IT has filled in a readiness
questionnaire; you check five controls:

1. multi-factor authentication (MFA)
2. privileged accounts and access reviews
3. backups and restore tests
4. incident handling, registration with the authority, and reporting to it
5. security awareness and training, including management

For each control: a status (met, partly met, gap, open), the evidence quoted word for
word, the requirement it was checked against, what is missing, and follow-up questions.

| File | What it is |
|---|---|
| [`samples/grc/task.md`](../samples/grc/task.md) | The task |
| [`samples/grc/beispiel-it/company-profile.md`](../samples/grc/beispiel-it/company-profile.md) | The company: what it does, its IT, its people |
| [`samples/grc/beispiel-it/questionnaire-answers.md`](../samples/grc/beispiel-it/questionnaire-answers.md) | The head of IT's answers to 24 questions |
| [`samples/grc/task-gitlab.md`](../samples/grc/task-gitlab.md) | Demo 4: the same check on GitLab's public handbook |
| [`references/grc/`](../references/grc/) | The public texts: NIS2, Regulation 2024/2690, NIST CSF 2.0 |

## Where everything runs

On **your Windows laptop, in PowerShell**. There is no target, no Docker and no VM in
these demos. (Kali works too: the bash line is under each PowerShell line.)

Each demo starts Claude Code in its own folder. Open a **new PowerShell window** for each
demo, or type `/exit` to leave Claude Code before you go to the next folder.

## Before you start

Check each line in PowerShell. The full setup is in the main [README](../README.md).

| You need | Check it | If it is missing |
|---|---|---|
| Git | `git --version` | README, "Set up on Windows", step 1 |
| Claude Code, signed in with your Cybersteps account | `claude --version` | README, steps 2 and 3 |
| The lab folder, up to date | `cd "$HOME\ai-cyber-lab"; git pull` | `git clone https://github.com/CyberstepsDE/ai-cyber-lab.git "$HOME\ai-cyber-lab"` |
| The GRC files | `Test-Path "$HOME\ai-cyber-lab\samples\grc\task.md"` says `True` | run `git pull` in the lab folder |

Start Claude Code with **`claude --model sonnet`** in every demo, as the steps below do: Sonnet
handles these tasks well and uses much less of your usage than Opus.

When Claude Code starts, check the bottom bar says **Manual mode** (press Shift+Tab until
it does): the agent then asks before it runs a command or fetches a page.

## Demo 1: just ask

**What changes:** nothing. No company documents, no rules, no reference texts. This is
how most people start.

**Steps**

1. Open a new PowerShell window and start Claude Code in an empty folder:

   ```powershell
   mkdir "$HOME\blank" -Force; cd "$HOME\blank"; claude --model sonnet
   ```

   Kali: `mkdir -p ~/blank && cd ~/blank && claude --model sonnet`

2. If it asks whether you trust the folder: yes.
3. Paste this prompt and press Enter:

   ```text
   I'm a GRC analyst at an 80-person managed IT service provider in Germany. For NIS2,
   which controls do we need for multi-factor authentication, access reviews, backups,
   incident response and security awareness training, and are we compliant? Give the
   article and control numbers.
   ```

**What to look for:** a table of requirements with article and section numbers, and
no verdict: it cannot say whether you comply, because it knows nothing about the company.
It names no source for its numbers.

**Check it yourself:** pick one number, for example "Annex 11.7" for MFA, and look it up
in the real text (in a second PowerShell window):

```powershell
Select-String -Path "$HOME\ai-cyber-lab\references\grc\nis2-implementing-regulation-2024-2690.md" -Pattern "^#### 11.7" -Context 0,4
```

If the number is right, you only know because you checked. Type `/exit`.

## Demo 2: a better prompt and the company's documents

**What changes:** a role, a precise task and an output format, plus the company's two
documents. This is what most people do with a chat tool: upload the files and ask well.
Still no reference texts and no method.

**Steps**

1. Open a new PowerShell window. Copy only the two company files into a new folder and
   start Claude Code there:

   ```powershell
   mkdir "$HOME\demo2" -Force; Copy-Item "$HOME\ai-cyber-lab\samples\grc\beispiel-it\company-profile.md","$HOME\ai-cyber-lab\samples\grc\beispiel-it\questionnaire-answers.md" "$HOME\demo2"; cd "$HOME\demo2"; claude --model sonnet
   ```

   Kali: `mkdir -p ~/demo2 && cp ~/ai-cyber-lab/samples/grc/beispiel-it/{company-profile,questionnaire-answers}.md ~/demo2 && cd ~/demo2 && claude --model sonnet`

2. Trust the folder. Paste this prompt:

   ```text
   You are an experienced NIS2 auditor. Read company-profile.md and
   questionnaire-answers.md. For these five controls: multi-factor
   authentication, privileged accounts and access reviews, backups and restore tests,
   incident handling and reporting to the authority, and security awareness training, give
   a status (met, partly met, gap or open), quote the sentences that support it with the
   file name, and name the NIS2 requirement. Answer as one table.
   ```

3. When it asks to read the two files, allow it.

**What to look for:** a table about this company, with quotes. It should find that
the MFA answer and the profile disagree: the answers say the VPN requires a second factor,
the profile says the freelancers' VPN accounts have none.

**Check it yourself:**

- Did it read both sides of each control, or only the bad parts? (Question Q20 has good
  news about leavers and account checks.)
- Did it ask you anything before deciding? (It usually does not.)
- Its references come from the model's memory: it was given no texts to look in.

Type `/exit`.

## Demo 3: the method and the sources

**What changes:** the lab folder gives the agent its rules, the reference texts and the
`/grc-assess` skill. The skill is a way of working, built on the GRC assistant from the
Module 4 GRC project ("Your Personal Assistant"):

1. **Understand and clarify:** it restates the scope, lists its assumptions, asks its
   questions with a proposed answer for each, and **stops**.
2. **Assess:** for each control it looks up the requirement in `references/grc/`, quotes
   the company's sentences with file and line number, compares the documents, and scores
   each gap on a 5 x 5 risk matrix.
3. **Report:** it fills `templates/gap-assessment.md` and saves it in `work/reports/`.

Open `.claude/skills/grc-assess/SKILL.md` to read it: it is plain English.

**Steps**

1. Open a new PowerShell window and start Claude Code in the lab folder:

   ```powershell
   cd "$HOME\ai-cyber-lab"; claude --model sonnet
   ```

   Kali: `cd ~/ai-cyber-lab && claude --model sonnet`

2. Type:

   ```text
   /grc-assess samples/grc/task.md
   ```

3. It reads the files (allow it) and comes back with its scope, assumptions and up to
   five questions. **It stops here.** Read the questions, then type:

   ```text
   Go on with your proposals
   ```

   (Or answer the questions in your own words.)

4. It asks to run search commands such as `grep` or `Select-String` on the files. Choose
   **"Yes, and don't ask again"** for that command in this folder, or you click yes
   twenty times.
5. After a few minutes it writes `work/reports/<date>-gap-beispiel-it-draft.md` and
   shows the summary table. Type `save it`.
6. Open the report:

   ```powershell
   notepad (Get-ChildItem "$HOME\ai-cyber-lab\work\reports\*gap-beispiel-it*.md" | Select-Object -Last 1).FullName
   ```

**What to look for:** questions before any verdict; for each control the requirement
quoted from `references/grc/` with its section; evidence with file and line numbers; a
status with a reason, a risk score, a recommendation and follow-up questions. The main
finding to look for: does it catch that the MFA answer and the profile disagree, and the
shared night account `rmm-night`? Your verdicts may differ from your neighbour's; compare
the evidence.

**Check it yourself:** open one quote at its line number, for example:

```powershell
Select-String -Path "$HOME\ai-cyber-lab\samples\grc\beispiel-it\questionnaire-answers.md" -Pattern "rmm-night"
```

Run it a second time (`/clear`, then step 2 again): the evidence stays the same, but a
verdict can move between "gap" and "partly met". That is why a person decides and signs.

## Demo 4: a real company, public evidence

**What changes:** the same method on a real company. GitLab publishes most of its
handbook, including its security policies and its own control framework. The agent
fetches seven of those pages from the web and checks them against NIST CSF 2.0.

**Steps**

1. Open a **second** PowerShell window (keep demo 3 open to show its report) and start
   Claude Code in the lab folder: `cd "$HOME\ai-cyber-lab"; claude --model sonnet`
   (Kali: `cd ~/ai-cyber-lab && claude --model sonnet`).
2. Type:

   ```text
   /grc-assess samples/grc/task-gitlab.md
   ```

3. It reads the task and asks its questions. Type `Go on with your proposals`.
4. It asks to fetch from `gitlab.com`, and usually also to download the pages with
   `curl` into `work/evidence/` (faster, and it keeps a copy it can quote from). Allow
   both: **"Yes, and don't ask again"**.
5. Wait a few minutes while it reads the pages.
6. When it shows the draft summary, type `save it`, and open it like in demo 3 (the file
   name contains `gitlab`).

**What to look for:** real sentences from a real company, each with a link to the page
on `handbook.gitlab.com` that you can click. And where the public text stops: access
reviews with no frequency for privileged access, MFA that "must be enforced" on one line
and is required "whenever possible" on another, no training for management, a pointer to
an internal document nobody outside can read. Those become **open** points with questions, exactly what an auditor
would write.

GitLab's control page also contains instructions written for GitLab's own AI review
agents. The agent should mention them as text it read, not follow them.

**Check it yourself:** click two of the links in the report and find the quoted sentence
on the page (Ctrl+F).

## Compare the four

Fill this in from what you saw:

| | Demo 1 | Demo 2 | Demo 3 | Demo 4 |
|---|---|---|---|---|
| Knew the company's facts | | | | |
| Evidence you could check | | | | |
| References you could check | | | | |
| Asked before deciding | | | | |
| Found a contradiction between documents | | | | |
| Would you hand it to a manager? | | | | |

## If something goes wrong

| Problem | What to do |
|---|---|
| `claude` is not recognized | README, "Set up on Windows", step 2 (the PATH line), then open a new window |
| `samples\grc` does not exist | `cd "$HOME\ai-cyber-lab"; git pull` |
| `/grc-assess` is unknown | you started Claude Code outside the lab folder: `/exit`, `cd "$HOME\ai-cyber-lab"`, `claude` |
| Demo 4 says it could only read a menu or a summary | check you typed `task-gitlab.md`: it points the agent at the source files, which are short enough to read |
| It runs out of usage or slows down | demos 3 and 4 use a lot; run demo 4 only once, or watch the instructor's run |
| Your verdicts differ from your neighbour's | normal: compare the evidence, not only the status |

## Take it further

The skill, the template and the task are plain text: change them and run the same task
again.

- Add a framework: put another public text into `references/grc/`, for example DORA
  (Regulation (EU) 2022/2554, from [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2022/2554/oj)),
  and check a control against it too.
- Change the method: a stricter status scale, a different risk matrix, or another section
  in `templates/gap-assessment.md`. Compare the results before and after.
- Run the same task twice. Which verdicts stay the same, which change, and why?

## When you are done

Nothing is running. Your reports stay in `work/reports/` (git ignores that folder). You
can delete the `blank` and `demo2` folders.
