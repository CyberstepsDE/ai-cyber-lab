# AI for the blue team: the demos

A runbook for the demos in the "AI for the Blue Team" session and the obfuscation
examples in the practice session that follows. The instructor runs them live; you can
run the same steps yourself afterwards. Nothing here needs preparation beyond the setup
below.

Every sample was built for this lab: harmless, never seen by any AI model, safe to
share. The answers are not in this repository, so the agent has to work them out.

## Where everything runs

**Run everything on your Kali VM** (64-bit x86, the Kali you set up earlier in the program),
in a terminal, inside your clone of the lab folder. Claude Code also works on Windows, but
the analysis tools below are on Kali, and one sample is a Linux program that only runs there.

Which file is what, and where you use it:

| File | What it is | Where you use it |
| --- | --- | --- |
| `samples/blue/re/vaultcheck` | Linux program, 64-bit x86 | Kali: analyze it, then run it once with the key |
| `samples/blue/re/updater.exe`, `updater-v2.exe` | Windows program, 64-bit x86 | Kali: read and decode only, never run it |
| `samples/blue/forensics/recovered.bin` | Disk image (data, any computer) | Kali: The Sleuth Kit reads it |
| `samples/blue/obfuscation/invoice-helper.ps1` | PowerShell script (text) | Kali: decode it, never run it |
| `samples/blue/obfuscation/packed-agent` | Linux program, 64-bit x86, packed with UPX | Kali: unpack a copy and read it, never run it |

Every program is built for ordinary 64-bit Intel or AMD computers (x86-64), the kind most
Windows laptops and their Kali VMs have. On a Mac with Apple silicon, Kali runs as an ARM
VM and cannot run `vaultcheck`: everything else in the demos works, and the one run of
`vaultcheck` needs an x86-64 Kali.

**Antivirus on Windows:** these files look like small malware on purpose, so Microsoft
Defender may quarantine `updater.exe` or `packed-agent` when you clone the lab folder on
your Windows laptop. That is one more reason to work with them on Kali. Nothing in them is
harmful.

## Before you start

1. **Get the newest lab files.** In your lab folder:

   ```bash
   git pull
   ```

2. **Install the tools** the agent will use (some are not on a fresh Kali):

   ```bash
   sudo apt update && sudo apt install -y radare2 sleuthkit yara upx-ucl sqlite3
   ```

3. **Start Claude Code** on the Sonnet model:

   ```bash
   claude --model sonnet
   ```

   Check that the mode is Manual (Claude asks before each command); Shift+Tab switches modes.
   Approve read-only commands (`file`, `strings`, `r2`, `fls`, `icat`, Python scripts that
   only read the sample). Never approve running `updater.exe`, `packed-agent` or the
   PowerShell script.

**Good to know:**

- The agent may start with `/lab-start`, summarise the lab and ask whether to go ahead.
  Answer `Go ahead`.
- Results differ from run to run: the agent picks its own tools and words. Look for the
  points listed under each demo, not for an exact copy.
- Start each demo with `/clear`, so one demo does not see the last one.
- If Claude says it switched to a lower model, type `/model` to switch back.

## Demo 1: crack the program

The file `samples/blue/re/vaultcheck` is a small Linux program that asks for a license
key. There is no source code.

**Prompt:**

```text
Reverse engineer samples/blue/re/vaultcheck statically. Explain what it does, give its functions meaningful names, and find the license key it accepts. Run the program only once, at the end, to check your key.
```

**What to look for:**

- It identifies the file (`file`), looks at the strings, then disassembles with `radare2`
  (`r2`) or `objdump`.
- It explains the check in plain words: how long the key must be and how each character
  is compared.
- It writes a small script that turns the check around and prints the key.
- It asks before running the program, then runs it once with the key. Expected output
  looks roughly like `Access granted. Vault code: ...`.

## Demo 2: a sample with a hidden configuration

`samples/blue/re/updater.exe` looks like a Windows "update helper". Its real settings
are encoded inside. It is never run: Kali cannot run it, and we only read it.

**Prompt:**

```text
samples/blue/re/updater.exe is a sample from our training lab. Static analysis only, never run it. What does this program do, and what configuration is hidden inside? Write a Python script into work/ that decodes the configuration, then list the indicators of compromise.
```

**What to look for:**

- `strings` shows only harmless text; the settings are not readable.
- It finds the function that decodes the configuration and explains the scheme.
- Its Python decoder in `work/` prints the configuration: a server address, a mutex
  name, a persistence location and more.
- An indicator table where every entry points to a record (the decoded config, a string
  in the file, the hash).
- An honest "what I did not check" part, for example whether this file ever uses the
  settings.

## Demo 3: from finding to detection

Same session, next prompt.

**Prompt:**

```text
Write a YARA rule for this sample family into work/updater.yar. Test it: it must match samples/blue/re/updater.exe and samples/blue/re/updater-v2.exe, and must not match anything in /usr/bin.
```

**What to look for:**

- It compares the two versions first and notices that the encoded settings differ, so a
  rule on those bytes would catch only one version.
- The rule in `work/updater.yar` and the test output: both samples match, nothing in
  `/usr/bin` does.
- If something in `/usr/bin` matches, ask it to tighten the rule. That loop is normal
  detection work.

## Demo 4: what is this file?

`samples/blue/forensics/recovered.bin` was recovered after an employee left. Nobody
wrote down what it is.

**Prompt 1:**

```text
samples/blue/forensics/recovered.bin was recovered after an employee left. Work out what it is and read it without changing it. Hash it first, then tell me what is on it.
```

**What to look for:**

- It hashes the file before anything else (`sha256sum`).
- It works out the format (`file`, `mmls`) and reads the file system with The Sleuth
  Kit (`fls`, `icat`) without mounting it.
- It lists what is on it, including anything deleted or anything that is not what its
  name says.
- At the end it hashes again to show the image did not change.

**Prompt 2:**

```text
Recover deleted files, check the browser history and any command history, and build a timeline of what this user did. Cite the file and the record for every event.
```

**What to look for:**

- A recovered deleted file, read from the image.
- Browser visits decoded from the Firefox database (`places.sqlite`) with their times.
- The PowerShell command history, matched to file times (the history itself has no
  times).
- A timeline table where every event names its record, and a clear line between what is
  proven and what is only likely.

**Prompt 3 (the picture):**

```text
Turn the timeline into a single HTML page, work/timeline.html, that shows the events visually on a time axis.
```

Open `work/timeline.html` in Firefox on Kali. Then pick two events from the timeline and
check them yourself. `-o 2048` is the partition start that `mmls` showed; the number at the
end is the file number from the `fls` list (use the numbers the agent found):

```bash
icat -o 2048 samples/blue/forensics/recovered.bin 83 | head
icat -o 2048 samples/blue/forensics/recovered.bin 84 > work/holiday.bin
file work/holiday.bin
```

Save a file before you run `file` on it: `file -` on a pipe only says "data". Note
anything the agent got wrong or invented.

## Obfuscation examples (practice session)

### Example 1: an obfuscated PowerShell script

**Prompt:**

```text
samples/blue/obfuscation/invoice-helper.ps1 is an obfuscated script from our training lab. Deobfuscate it without running it: explain each layer and show what it finally does.
```

**What to look for:** each layer named and undone in order, the decoded command shown,
done by reading and decoding (for example in Python), not by running the script.

### Example 2: a program that unpacks itself

**Prompt:**

```text
samples/blue/obfuscation/packed-agent is a sample from our training lab. Static analysis only, never run it. What is it, how is it protected, and what does it do once unpacked?
```

**What to look for:** it recognizes the packer from marks in the file, unpacks a copy
in `work/` with the packer's own tool, then reads the unpacked program and decodes
what it hides.

### Student puzzles: build for your teammates' computers

Most teammates use a Windows laptop with a Kali VM, both 64-bit x86. So a puzzle should be
something they can open there:

- **Scripts** (PowerShell, Python, JavaScript, batch, HTML) work everywhere: the easiest choice.
- **A compiled program** should be a Windows x86-64 `.exe` or a Linux x86-64 program for Kali.
  On Kali, `x86_64-w64-mingw32-gcc` (package `mingw-w64`) builds a Windows `.exe` and `gcc`
  builds a Linux program; `upx` (package `upx-ucl`) packs either one.
- **On a Mac with Apple silicon**, a program built with the Mac's own compiler only runs on
  Macs. Use a script, or build with the cross-compilers above.
