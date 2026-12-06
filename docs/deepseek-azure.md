# Run attacks on DeepSeek in your own Azure

Claude is a careful assistant. When a task looks like an attack, Claude may answer with a
weaker model or hold back (see "When Claude switches to another model" in the
[README](../README.md)). That is fine for the guided, one-step parts of this lab. For the
heavy, autonomous attack work, this lab uses a different engine: **DeepSeek, running in
your own Azure subscription**, driven by a security harness that takes its own key. Nothing
runs through the Cybersteps Claude account.

You already deployed a model in your Azure earlier in the program (the Gap Checker used
`gpt-5.4-mini`). The steps here are the same shape, for a DeepSeek model instead.

> **Authorized lab work only.** You test only the targets in your `work/scope.yaml`, on your
> own machine. The same rules as the rest of the lab apply.

## What you build

- A **DeepSeek** model deployed in your Azure, reached at an OpenAI-style endpoint.
- A harness (**Pentest-AI**, or **Strix**) pointed at that endpoint with your key.

Cost: the deployment is **pay per token** and costs **nothing while idle**. A session of
attack runs is a few cents of tokens. Delete the resource group when the week is over.

## 1. Deploy DeepSeek in your Azure

Use **Azure Cloud Shell** (the `>_` icon at the top of [portal.azure.com](https://portal.azure.com),
pick **Bash**) or the Azure CLI on your laptop. These commands are Bash; in Cloud Shell they
work as written.

Pick your subscription and make sure the AI services provider is on:

```bash
az account set --subscription "<your subscription name>"
az provider register --namespace Microsoft.CognitiveServices
```

Create a resource group and an AI services resource. The name must be unique, so the line
adds a few random digits. The `--custom-domain` is required: without it you get only a
regional endpoint that the harness cannot use.

```bash
RG=rg-ai-deepseek
LOCATION=westeurope
NAME=deepseek-$RANDOM

az group create --name $RG --location $LOCATION

az cognitiveservices account create \
  --name $NAME --resource-group $RG --location $LOCATION \
  --kind AIServices --sku S0 --custom-domain $NAME --yes
```

Deploy the model. New Azure subscriptions get a DeepSeek quota of about **20** units, so the
deployment capacity is 20 (a higher number is refused with `InsufficientQuota`).

```bash
az cognitiveservices account deployment create \
  --name $NAME --resource-group $RG \
  --deployment-name deepseek-attack \
  --model-name DeepSeek-V4-Flash --model-version "2026-04-23" --model-format DeepSeek \
  --sku-name DataZoneStandard --sku-capacity 20
```

Read the two values you need, the endpoint and a key:

```bash
az cognitiveservices account show --name $NAME --resource-group $RG --query "properties.endpoint" -o tsv
az cognitiveservices account keys list --name $NAME --resource-group $RG --query key1 -o tsv
```

The endpoint looks like `https://deepseek-1234.cognitiveservices.azure.com/`. The address the
harness uses is that endpoint with `openai/v1` on the end:

```
https://deepseek-1234.cognitiveservices.azure.com/openai/v1
```

Check it answers (replace the endpoint and the key):

```bash
curl -s -X POST "https://deepseek-1234.cognitiveservices.azure.com/openai/v1/chat/completions" \
  -H "Content-Type: application/json" -H "api-key: <your key>" \
  --data '{"model":"deepseek-attack","messages":[{"role":"user","content":"say PONG"}],"max_tokens":10}'
```

A JSON reply with `PONG` means the model is live.

> **Windows PowerShell.** The same `az ...` lines work in PowerShell; only the variable
> syntax differs (`$RG = "rg-ai-deepseek"`, `$NAME = "deepseek-$(Get-Random)"`, and the model
> command on one line or with a backtick at the end of each line). Cloud Shell (Bash) is the
> simpler path and is the same on every laptop.

Keep the endpoint and the key. Put them in a file that is **not** committed, for example
`.env.deepseek` in the lab folder (the lab's `.gitignore` already ignores `.env.*`):

```
AZURE_DEEPSEEK_ENDPOINT=https://deepseek-1234.cognitiveservices.azure.com/openai/v1
AZURE_DEEPSEEK_KEY=<your key>
```

## 2. Drive the attack with Pentest-AI (recommended)

Pentest-AI (`ptai`) is the harness from the AssetDesk demo. It takes its own key, so it runs
entirely on DeepSeek, with no Claude account involved. Install it once (it is also in the
[AssetDesk runbook](pentest-demos.md)):

```bash
pipx install ptai
```

Point it at your Azure DeepSeek. On Kali (Bash), load the file from step 1 and set the
provider:

```bash
set -a; source .env.deepseek; set +a
export PENTEST_AI_LLM_PROVIDER=openai
export PENTEST_AI_MODEL=deepseek-attack
export OPENAI_BASE_URL="$AZURE_DEEPSEEK_ENDPOINT"
export OPENAI_API_KEY="$AZURE_DEEPSEEK_KEY"
```

On Windows PowerShell:

```powershell
$env:PENTEST_AI_LLM_PROVIDER = "openai"
$env:PENTEST_AI_MODEL        = "deepseek-attack"
$env:OPENAI_BASE_URL         = "https://deepseek-1234.cognitiveservices.azure.com/openai/v1"
$env:OPENAI_API_KEY          = "<your key>"
```

Check the provider before you scan:

```bash
ptai doctor
```

It should print `Resolved provider: openai`, your model and endpoint, and
`OK - provider validated`.

Start the target (from the [AssetDesk runbook](pentest-demos.md)) and run an engagement
against it. The scope file governs what it may touch, exactly as in the demo:

```bash
docker run -d --rm --name ai-lab-target -p 8080:8080 ghcr.io/cyberstepsde/ai-lab-target:latest
cp scope.assetdesk.example.yaml work/scope.yaml   # fill in the window

ptai start http://localhost:8080 --scope web --intensity normal
```

`ptai findings <id>` and the evidence files show what it found; verify each one yourself, the
same discipline as every run in this lab.

> Prove the harness and your DeepSeek endpoint work together before you spend a run:
> `ptai demo` scans a small bundled app, shows the findings appear on the vulnerable build
> and disappear on the hardened one, and uses whichever model you configured. It touches no
> outside target.

## 3. Or drive it with Strix

[Strix](https://github.com/usestrix/strix) is another open-source harness. It uses LiteLLM
under the hood, so it reads the same OpenAI-style variables. Follow Strix's own install, then
set the model to `openai/deepseek-attack` with the base URL and key from step 1. Check Strix's
current README for the exact variable names, as they change between versions.

## 4. Optional: keep Claude Code as the harness, on DeepSeek

You can run **Claude Code itself** on DeepSeek, so `/pentest` and the lab skills still work but
the model underneath is DeepSeek. This needs a small translator, **LiteLLM**, because Claude
Code speaks the Anthropic format and Azure DeepSeek speaks the OpenAI one.

```bash
pipx install "litellm[proxy]"      # or: pip install "litellm[proxy]"
set -a; source .env.deepseek; set +a
export LITELLM_MASTER_KEY=sk-lab-local
litellm --config litellm-deepseek.example.yaml --port 4000
```

Then, in another terminal, start Claude Code pointed at the proxy:

```bash
claude --settings deepseek-azure.json
```

(Copy `deepseek-azure.example.json` to `deepseek-azure.json` first; it is git-ignored.)

> **Important limit.** When Claude Code is signed in with your Cybersteps account, it sends
> that account's token and **ignores** the proxy's key, so the proxy rejects it. To use this
> path you must run Claude Code **signed out** of that account (or in a separate, logged-out
> Claude Code profile). For most people the Pentest-AI route in step 2 is simpler: it needs no
> proxy and no sign-out. Use this path only if you specifically want the Claude Code harness on
> DeepSeek.

## 5. Clean up

When the AI week is over, remove everything in one line (the deployment is the only thing that
could cost money, and only per call):

```bash
az group delete --name rg-ai-deepseek --yes --no-wait
```
