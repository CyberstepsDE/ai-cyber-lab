# The task, part 2: the same gap check on a real company

> Practice task for demo 4 of the "AI for GRC" session. Same five controls as
> `task.md`, but the company is real and the material is public.

## The situation

GitLab, a software company, publishes most of its company handbook on the open web,
including its security policies and its own control framework. You check what its
**public** pages show for the same five controls. A public page shows what the company
says it does, not proof that it does it: write "stated in the public handbook" and name
the record an auditor would ask for.

## The five controls

1. **Multi-factor authentication (MFA)**
2. **Privileged accounts and access reviews**
3. **Backups and restore tests**
4. **Incident handling, and reporting to an authority**
5. **Security awareness and training, including management**

## Check against

NIST Cybersecurity Framework 2.0, in `references/grc/nist-csf-2.0.md`. (GitLab is not an
EU managed service provider, so Regulation 2024/2690 does not apply to it directly.)

## The material

The handbook pages are very long when rendered (mostly navigation), so read their
**source files**, which GitLab publishes too. Fetch only from
`gitlab.com/gitlab-com/content-sites/handbook`, and only these files:

- https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-and-technology-policies/access-management-policy.md
- https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-assurance/security-compliance/access-reviews.md
- https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/policies_and_standards/password-standard.md
- https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/engineering/gitlab-com/policies/backup/_index.md
- https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-operations/sirt/sec-incident-response.md
- https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-assurance/governance/sec-awareness-training.md
- https://gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content/handbook/security/security-assurance/security-compliance/sec-controls.md

## How to cite

Quote word for word. For each quote give the page's address on `handbook.gitlab.com`, so
a reader can click it: take the source address, remove
`gitlab.com/gitlab-com/content-sites/handbook/-/raw/main/content`, remove `.md` or
`_index.md`, and end it with `/`. Example: `.../security-operations/sirt/sec-incident-response.md`
becomes `https://handbook.gitlab.com/handbook/security/security-operations/sirt/sec-incident-response/`.

What the public pages do not show is **open**, with the question you would ask GitLab.
