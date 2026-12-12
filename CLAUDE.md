# CLAUDE.md

This file guides AI-assisted development work in this repository. It is a working file of the repository: it is not part of the published standard and is never copied to the `parcours-acs` site.

## What this repo is

Not app code. Documentary corpus: **ACS Groupe internal development standard** (v2.0, French). 20 numbered markdown docs (`00-…` to `19-…`) at repo root, contractual not indicative — "un travail qui ne satisfait pas les Definition of Done n'est pas terminé". Plus one Vue app (`parcours-acs/`) that renders the corpus as an interactive onboarding path, and a Claude Code skill (`acs-dev-guard/`) that enforces the standard against other repos' diffs.

Rule levels used throughout: **[MUST]** (default, mandatory), **[SHOULD]** (deviation needs one-line justification in review), **[MAY]** (optional). Since v2.0, rules are also scoped by **platform criticality level** (C1 internal tool, C2 client or public platform, C3 critical or sovereign system) and **platform profile** (P-WEB, P-API, P-FRONT, P-MOB, P-SITE, P-DATA, P-SIG). A `[C2+]` or `[C3]` marker applies only to the clause it follows. `00-classification-plateformes.md` §5 is the authoritative applicability matrix: when another doc disagrees with it, fix the other doc.

A rule outside a project's level or profile is `non applicable`, not a deviation. Deviations follow the two circuits of `17-registre-risques-derogations.md` §3: the *écart léger* (strict conditions and exclusions) or an approved ADR. Invariants (`README.md`) are only waived by ADR.

## Repo structure

- `00-…19-….md` — the standard itself, root level, read in numbered order (see reading path in `README.md`). `00` (classification) comes first.
- `MATRICE-ADOPTION.md` — per-project audit tool (controls, levels, status, evidence, owner), copied into consuming projects and revalidated at each project gate.
- `16-cartographie-controles-internationaux.md` — control register (`ACS-*` IDs) mapped to NIST SSDF, OWASP SAMM/ASVS, SLSA, CIS, ISO 27001, SOC 2, NIST CSF, WCAG 2.2 AA, DORA.
- `17-registre-risques-derogations.md` — risk and deviation register.
- `GUIDE-MIGRATION-V2.md` — how existing projects move from v1.x to v2.0.
- `docs/adr/` — decisions about the standard itself (e.g. `ADR-001` traces every [MUST] made non-applicable to a level in v2.0).
- `acs-dev-guard/` — Claude Code **skill** (`SKILL.md` + `references/*.md`, a synced copy of the root docs, + `evals/evals.json`); `acs-dev-guard.skill` is its packaged archive (README, SKILL.md, references).
- `parcours-acs/` — Vue 3 + Vite SPA presenting the corpus as an interactive course (`src/App.vue`, `src/components/`, `src/data/`), with a PocketBase backend (`pocketbase/`).
- `CHANGELOG.md` — versioned history of corpus changes (required for any edit to the standard).
- `Standards-Developpement-ACS-Groupe.docx` — Word edition of the corpus, **generated** by `python3 scripts/gen-docx.py` (pandoc, styles from `scripts/gabarit-reference.docx`). Never edit it by hand; regenerate it once the corpus is stable for a release, and commit it with the release.

## Working on the corpus (docs 00–19, MATRICE, registers)

- Never edit `acs-dev-guard/references/` by hand. Edit the root doc, then run `node scripts/sync-references.mjs` (CI runs it with `--check`). The script's file list must include any new numbered doc.
- Corpus changes go through PR review and get an entry in `CHANGELOG.md` (motive, impact, effective date, expected evidence).
- Don't invent or soften rules. Making a [MUST] non-applicable to a level, or adding an exception, requires a recorded decision (`docs/adr/`) and, for projects, the register mechanism of `17-registre-risques-derogations.md` — never a silent edit.
- When a rule changes for one level, propagate it everywhere it appears: the applicability matrix (`00` §5), the source doc, the control register (`16`), the adoption matrix, the self-audit checklist (`14`), the migration guide, and the `parcours-acs` data.
- Version numbers in `09-toolchain.md` are dated checkpoints: verify them against the vendor's official source, record the date and support status, and mark anything not re-verified as such.
- Keep the routing table in `acs-dev-guard/SKILL.md` ("Table de routage") in sync when adding, renaming or removing a doc, and update `evals/evals.json` when routing or blocking logic changes. Rebuild `acs-dev-guard.skill` after changing the skill or its references.

## `parcours-acs/` (Vue app)

```bash
cd parcours-acs
npm ci
npm run dev       # Vite dev server (runs gen-lexique, sync-docs, gen-bareme first)
npm run build     # production build → dist/ (same generators first)
npm run preview   # preview the build
```

- Content lives in `src/data/` and must stay consistent with the root corpus, never a fork of the rules.
- `scripts/sync-docs.mjs` publishes an **explicit list** of documents to `public/docs/` and deletes any other copy there. Working files (`CLAUDE.md`, internal reviews, implementation directives) are never published. Add a document to the list only if the site must serve it.
- `LEXIQUE.md` is generated from `src/data/lexique.js`, and `pocketbase/pb_hooks/bareme.json` from `src/data/quiz.js`: commit their regenerated output (CI fails otherwise).
- Progress is stored per module id and, for objectives, **by array index**: never insert an objective in the middle of an existing module's list (append it) and never rename a module id.
- Adding a module raises the number of modules required for the attestation; keep counts in `ATTESTATION.md`, the PocketBase notes and the onboarding doc consistent.
- `parcours-acs/dist/` is committed but built by CI for GitHub Pages: do not commit local rebuilds of it.

## `acs-dev-guard/` (the enforcement skill)

Read `acs-dev-guard/SKILL.md` before touching it — it defines the classification step (read `/docs/classification.md`; without it, provisional analysis and no global verdict), the routing table, the always-active absolute checks (no secrets, no prod data in fixtures, no CI bypass, no disabled security control, Conventional Commits, no unjustified new dependency), and the profile-based pedagogy adaptation (`.acs-profil`: junior/intermediaire/senior — adapts explanation depth only, never the verdict).

## Commits and pull requests

Commits are authored as `Vincent Férié EKISSI <ekissi@acsgroupe.ci>`, in Conventional Commits format. No AI attribution in commit messages, PR descriptions or published files.

## Checks before pushing

```bash
node scripts/sync-references.mjs --check
node scripts/check-liens.mjs
cd parcours-acs && npm run build && cd .. && git status   # regenerated LEXIQUE, public/docs, bareme committed
```
