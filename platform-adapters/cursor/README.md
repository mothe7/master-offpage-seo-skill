# Cursor Platform Adapter

Canonical source of truth remains `.agents/skills/master-offpage-seo/`.

## Installation Path, Discovery & Safeguards
* **Install Location:** Canonical `.agents/skills/master-offpage-seo/` (or `.cursor/skills/master-offpage-seo/` / `~/.cursor/skills/master-offpage-seo/` for standalone Package B), plus optional project rule `.cursor/rules/master-offpage-seo.mdc` from `master-offpage-seo.mdc.template`.
* **Files Copied or Linked:** Keep `.agents/skills/master-offpage-seo/` intact; optionally copy `master-offpage-seo.mdc.template` to `.cursor/rules/master-offpage-seo.mdc` via `adapter-sync`.
* **Agent Discovery & Safeguard Communication:** Per Cursor docs, Cursor discovers Agent Skills under `.agents/skills/` (and `.cursor/skills/`) and applies `.cursor/rules/*.mdc` rules scoped by `globs` (`alwaysApply: false`) communicating operating modes, website isolation, and human approval requirements. Python/DB checks remain authoritative.
* **Python Engine Invocation:** `./launch.sh <cmd>` / `.\launch.ps1 <cmd>`, `master-offpage-seo`, or `./.venv/bin/python -m agents.orchestrator` / `.\.venv\Scripts\python.exe -m agents.orchestrator`.
* **Validate Installation:** Run `validate_skill.py --standalone --json` on standalone skill installs or `master-offpage-seo validate-skill --check-mirrors --strict-deps` inside the repo.
* **Safe Update:** Update `.agents/skills/master-offpage-seo/` and inspect `.cursor/rules/master-offpage-seo.mdc` parity with dry-run `adapter-sync` first (never silently overwrites edited rule files).

## Safe Dry-Run Inspection & Explicit Setup
Cursor supports `.agents/skills/` as well as optional project rules under `.cursor/rules/*.mdc`. Never silently overwrite an existing `.cursor/rules/master-offpage-seo.mdc` file.

### Check or Install `.cursor/rules/master-offpage-seo.mdc` (Windows / POSIX)
```bash
# Dry-run check (safe, zero writes)
./.venv/bin/python -m agents.orchestrator adapter-sync --target cursor-rule --dest ./.cursor/rules/master-offpage-seo.mdc

# Explicit install (refuses to overwrite conflicting existing rule unless --force)
./.venv/bin/python -m agents.orchestrator adapter-sync --target cursor-rule --dest ./.cursor/rules/master-offpage-seo.mdc --apply
```
*(Replace `./.venv/bin/python` with `.\.venv\Scripts\python.exe` on Windows PowerShell.)*

## Compatibility Status
* **Verified Behavior:** Template integrity, parity inspection, and `.venv` Python orchestrator CLI commands are verified locally in this repository.
* **Documentation-Based Behavior:** Per Cursor documentation, Cursor discovers Agent Skills in `.agents/skills/` (as well as `.claude/skills/` and `.cursor/skills/`) and applies `.cursor/rules/*.mdc` policies based on rule metadata (`globs` / `alwaysApply` / relevance).
* **Not Tested Live:** Live Cursor Composer/Agent sessions, `.mdc` glob activation, and `/master-offpage-seo` slash-command invocation were not executed live in this environment.
* **Unsupported Features & Adapter Requirements:** Template defaults `alwaysApply: false` with scoped `globs` so SEO rules attach cleanly without hijacking unrelated workspace edits; deterministic mode, isolation, and approval enforcement reside strictly in Python orchestrators and database constraints.
