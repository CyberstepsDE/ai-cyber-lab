# GRC references

Public texts the agent reads instead of guessing. Every file says where it comes from and
when it was fetched. Only the official publications are authentic; these copies are for
practice.

| File | What it is | Source and reuse |
|---|---|---|
| `nis2-directive-2022-2555.md` | Directive (EU) 2022/2555 (NIS2): who is covered, Article 20 (management), Article 21 (the ten areas of measures), Article 23 (reporting) | EUR-Lex, CELEX 32022L2555. EU legal texts may be reused (Commission Decision 2011/833/EU). |
| `nis2-implementing-regulation-2024-2690.md` | Commission Implementing Regulation (EU) 2024/2690: the detailed, checkable requirements behind Article 21 for managed service providers and other digital providers (Annex sections 1 to 13) | EUR-Lex, CELEX 32024R2690. Same reuse terms. |
| `nist-csf-2.0.md` | NIST Cybersecurity Framework 2.0: six functions (Govern, Identify, Protect, Detect, Respond, Recover) and their outcomes, such as PR.AA-03 | NIST CSWP 29. A US government work, not subject to copyright in the United States. |

## How they relate

- **NIS2** is the law: it says *what* a covered company must achieve. In Germany it applies
  through the BSI Act (BSIG).
- **Regulation 2024/2690** makes Article 21 concrete for providers such as managed service
  providers: this is the text an auditor checks against, line by line.
- **NIST CSF 2.0** is a voluntary framework: a common language for security outcomes that
  any organisation can use, whatever law applies to it.
- **The BSI Act (BSIG)** is the German law that turns NIS2 into national law (registration, reporting deadlines, management duties). Its text is not in this lab: when a finding depends on it, list it under "Not checked".
- **ISO/IEC 27001** is the certifiable standard most companies in Europe use for their
  security management. Its text is copyrighted, so it is not here; the questionnaire names
  its clause numbers only.

## Searching them

The files are long. Search instead of reading them whole, for example:

```bash
grep -n "^#### 11.7" references/grc/nis2-implementing-regulation-2024-2690.md
grep -n "PR.AA-0" references/grc/nist-csf-2.0.md
```
