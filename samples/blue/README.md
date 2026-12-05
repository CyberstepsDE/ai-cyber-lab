# Blue-team practice samples

Training files for the blue-team AI sessions. We built every one of them for this lab:
they are harmless, no AI model has seen them before, and they are safe to share. They
still look like the real thing, so treat them the way you would treat a real sample.

| Folder | File | What it is |
| --- | --- | --- |
| `re/` | `vaultcheck` | A small Linux program that asks for a license key. No source code. |
| `re/` | `updater.exe` | A Windows program that looks like an "update helper". Its settings are hidden inside. |
| `re/` | `updater-v2.exe` | A newer build of the same program, with different settings. |
| `forensics/` | `recovered.bin` | A file recovered after an employee left. Nobody wrote down what it is. |
| `obfuscation/` | `invoice-helper.ps1` | An obfuscated PowerShell script. |
| `obfuscation/` | `packed-agent` | A packed Linux program that unpacks itself when it starts. |

Every program here is built for ordinary 64-bit Intel or AMD computers (x86-64): Windows
laptops and their Kali VMs. The runbook says which file to use on which machine.

## Rules

- **Static analysis first.** Read and decode the files; do not run them. The one exception
  is the step in the runbook that checks a found license key with `vaultcheck`.
- **Work on Kali.** The runbook is [docs/blue-team-demos.md](../../docs/blue-team-demos.md).
- **The answers are not in this repository**, so the agent cannot read them. Your
  instructor has them.
