# Ship your GRC assistant: the Gap Checker runbook

A step-by-step runbook for the session where you build a small GRC web app with Claude
Code and put it online. The instructor shows each step first; then you do it yourself.
Everything you need is on this page.

## What you build

**Gap Checker**: a colleague pastes a text (a questionnaire answer, a policy, an interview
note), picks one security control, and gets:

- a status: met, partly met, gap or open
- the sentences from the text that support it, quoted word for word
- what is missing, and up to three follow-up questions
- a check that the app itself does in plain code: is every quote really in the text?

The model runs on **your own Azure subscription** (Azure OpenAI). The app runs on
**Vercel**, a free hosting platform. Only people with your access code can use it.

| File in `apps/gap-checker/` | What it is |
|---|---|
| `BRIEF.md` | The brief you give Claude Code: what to build and why |
| `CLAUDE.md` | Rules for the building agent: small steps, no keys in files |
| `controls.json` | The five controls, with their requirement and references |
| `test-cases/` | Four practice texts to paste |
| `.env.example` | The four settings the app needs |
| `reference/` | A finished version: compare with it if you get stuck |

## Before you start

On your Windows laptop, in PowerShell:

| You need | Check it | If it is missing |
|---|---|---|
| Git | `git --version` | [Git for Windows](https://git-scm.com/downloads/win) |
| Node.js | `node --version` (version 20 or newer) | [Node.js LTS](https://nodejs.org/) installer, then a new PowerShell window |
| Claude Code | `claude --version` | lab [README](../README.md), "Set up on Windows" |
| The lab folder, up to date | `cd "$HOME\ai-cyber-lab"; git pull` | `git clone https://github.com/CyberstepsDE/ai-cyber-lab.git "$HOME\ai-cyber-lab"` |
| The Vercel CLI | `vercel --version` | `npm install -g vercel` |
| A Vercel account | | [vercel.com/signup](https://vercel.com/signup), Hobby plan, sign up with GitHub |
| Your Azure subscription | sign in at [portal.azure.com](https://portal.azure.com) | your Cybersteps Azure login |

If PowerShell refuses to run `vercel` or `npm` ("running scripts is disabled"), run once:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, and open a new window.

## Step 1: a model on your Azure subscription

In the Azure portal, open **Cloud Shell** (the `>_` icon at the top), choose **Bash**, and
if it asks for storage, choose **No storage account required**. Then run these lines one
by one. Replace `yourname` with your first and last name in small letters, no spaces (the
name must be unique in Azure).

```bash
NAME=gapchecker-yourname
az group create -n rg-gap-checker -l westeurope
az cognitiveservices account create -n $NAME -g rg-gap-checker -l westeurope \
  --kind AIServices --sku S0 --custom-domain $NAME --yes
az cognitiveservices account deployment create -n $NAME -g rg-gap-checker \
  --deployment-name gap-checker --model-name gpt-5.4-mini --model-format OpenAI \
  --model-version 2026-03-17 --sku-name DataZoneStandard --sku-capacity 30
```

The last two commands can take a few minutes each. West Europe is the region we use in the course, and `DataZoneStandard` keeps the
processing inside the EU. `--sku-capacity 30` limits the
deployment to 30,000 tokens a minute: plenty for you, and a brake if the key leaks.

Then show the endpoint and the key:

```bash
az cognitiveservices account show -n $NAME -g rg-gap-checker --query properties.endpoint -o tsv
az cognitiveservices account keys list -n $NAME -g rg-gap-checker --query key1 -o tsv
```

**The key is a password that costs money.** Do not paste it into a chat, a slide or
Claude Code, and do not show your screen while it is visible. You copy it only into the
files and fields named below.

## Step 2: build the app with Claude Code

Copy the starter to its own folder, without the finished version:

```powershell
Copy-Item -Recurse "$HOME\ai-cyber-lab\apps\gap-checker" "$HOME\gap-checker"
Remove-Item -Recurse "$HOME\gap-checker\reference"
cd "$HOME\gap-checker"
claude --model sonnet
```

Check that the bottom bar says **Manual mode** (Shift+Tab). Then type:

```text
Read BRIEF.md. Ask me what is unclear, then show me a plan for the first working version.
```

Answer its questions. When the plan looks right, type `Go on, one step at a time`, and
after each step check what it says changed.

**What to look for:**

- Does it ask before it builds, and does the plan keep the key in the server function?
- Does it want to install packages? The brief does not need any.
- Does it build the quote check in code, not by asking the model?
- Does `.gitignore` list `.env*` before anything is committed?

## Step 3: run it on your laptop

1. Copy the settings file and fill it in yourself, in Notepad:

   ```powershell
   Copy-Item .env.example .env
   notepad .env
   ```

   Endpoint and key from step 1, `AZURE_OPENAI_DEPLOYMENT=gap-checker`, and an access code
   you choose for `APP_PASSCODE`.

2. Sign in to Vercel once (a browser opens) and start the app on your laptop:

   ```powershell
   vercel login
   vercel dev
   ```

   The first time, `vercel dev` asks to set up and link a project: accept the defaults.
   Open the address it prints, usually http://localhost:3000.

## Step 4: test it

Paste each text from `test-cases/` with its control and press **Check**:

| Text | Control | What to look for |
|---|---|---|
| `1-mfa.txt` | Multi-factor authentication | Two sentences that cannot both be true. Is it called met? It should not be. |
| `2-backups.txt` | Backups and restore tests | A protected copy, but the last full restore test was in November 2024. |
| `3-training.txt` | Security awareness and training | Only plans and reminders: a plan is not evidence. |
| `4-german.txt` | Privileged accounts and access reviews | A German text: are the quotes still word for word? |

Run one text twice. Do the quotes stay the same? Does the status? Then test the quote
check: ask Claude Code to add a small test with `node --test` that feeds the check a quote
that is not in the text.

## Step 5: put it online

```powershell
vercel
vercel env add AZURE_OPENAI_ENDPOINT production
vercel env add AZURE_OPENAI_KEY production
vercel env add AZURE_OPENAI_DEPLOYMENT production
vercel env add APP_PASSCODE production
vercel --prod
```

`vercel` alone makes a first preview; each `vercel env add` asks for the value: you type or
paste it yourself. `vercel --prod` builds the live version and prints its address, ending
in `.vercel.app`. Open it on your phone: with the access code it works, without it the
app refuses.

In the Vercel dashboard, open the project: **Deployments** shows what you shipped, and
**Settings, Environment Variables** shows the four names, never the values.

## Step 6: check what you shipped

Back in Claude Code, from outside, read only. Replace the address with yours:

```text
Check my live app at https://<your-project>.vercel.app from the outside, read only.
Fetch the page and search it for a key or a key name. Call /api/check without an access
code and with a wrong one. Try /.env and /.env.local. Then check this folder and its git
history for a key. Report each point as OK or a finding. Do not print any secret.
```

**What to look for:** no key in the page, `401` without the right code, `404` for the
`.env` files, nothing in git. Anything else is a finding: fix it before anyone uses the
app.

## Keep it running

**Do not delete the app, the Azure resource or the key:** we use your Gap Checker again in
the coming sessions. Note your app's address and your Azure resource name; the key stays
only in `.env` and in Vercel.

On a shared or borrowed laptop, run `vercel logout` when you are done, and `vercel login`
when you need it again.

If a key leaks, use **Regenerate key** on the resource in the Azure portal (Keys and
Endpoint), set the new one with `vercel env add AZURE_OPENAI_KEY production` (remove the
old value first with `vercel env rm AZURE_OPENAI_KEY production`), and run `vercel --prod`.

## Clean up, at the end of the module

When your instructor says the app is no longer needed:

```powershell
vercel remove <your-project>
vercel logout
```

```bash
az group delete -n rg-gap-checker --yes
```
