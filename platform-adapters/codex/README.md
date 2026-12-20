# OpenAI Codex Platform Adapter

Canonical source of truth remains `.agents/skills/master-offpage-seo/`.

## Installation Path, Discovery & Safeguards
* **Install Location:** Canonical `.agents/skills/master-offpage-seo/` in the repository/workspace (or user-level `~/.agents/skills/master-offpage-seo/` for standalone Package B reuse), plus optional root `AGENTS.md` from `AGENTS.md.template`.
* **Files Copied or Linked:** Keep `.agents/skills/master-offpage-seo/` intact (no skill copy needed inside this repo). Optionally sync `AGENTS.md.template` to `./AGENTS.md` via `adapter-sync`.
* **Agent Discovery & Safeguard Communication:** Per OpenAI Codex docs, Codex discovers `.agents/skills/*/SKILL.md` natively via frontmatter metadata and loads workspace `AGENTS.md` (`RESEARCH` default, `human_approved` + binding requirement, `INDEXING_ONLY` rule, `DATA UNAVAILABLE`). Python orchestrators and database constraints remain the deterministic enforcement layer.
* **Python Engine Invocation:** `./launch.sh <cmd>` / `.\launch.ps1 <cmd>`, `master-offpage-seo`, or `./.venv/bin/python -m agents.orchestrator` / `.\.venv\Scripts\python.exe -m agents.orchestrator`.
* **Validate Installation:** Run `validate_skill.py --standalone --json` on standalone copies or `master-offpage-seo validate-skill --check-mirrors --strict-deps` inside the repo.
* **Safe Update:** Replace `.agents/skills/master-offpage-seo/` cleanly and re-run `adapter-sync --target codex-agents --dest ./AGENTS.md` (dry-run by default; never silently overwrites a customized `AGENTS.md`).

## Safe Dry-Run Inspection & Explicit Setup
OpenAI Codex supports `.agents/skills/` natively and reads `AGENTS.md` if explicitly installed in the repository root. Never silently overwrite an existing root `AGENTS.md`.

### Check or Install `AGENTS.md` (Windows / POSIX)
```bash
# Dry-run check (safe, zero writes)
./.venv/bin/python -m agents.orchestrator adapter-sync --target codex-agents --dest ./AGENTS.md

# Explicit install (refuses to overwrite conflicting existing AGENTS.md unless --force)
./.venv/bin/python -m agents.orchestrator adapter-sync --target codex-agents --dest ./AGENTS.md --apply
```
*(Replace `./.venv/bin/python` with `.\.venv\Scripts\python.exe` on Windows PowerShell.)*

## Compatibility Status
* **Verified Behavior:** Template validation, dry-run parity checks, and local `.venv` Python CLI execution (`python -m agents.orchestrator`) are verified in this repository.
* **Documentation-Based Behavior:** Per OpenAI Codex documentation, Codex discovers `.agents/skills/<name>/SKILL.md` natively using YAML frontmatter progressive disclosure and reads workspace guidance from `AGENTS.md` (`AGENTS.override.md` takes precedence; default combined budget ~32 KiB).
* **Not Tested Live:** Live OpenAI Codex CLI interactive sessions, skill auto-activation, and workspace instruction loading were not executed live in this environment.
* **Unsupported Features & Adapter Requirements:** ChatGPT Go interactive plans do not include programmatic API access; Codex invokes local Python orchestrators through its shell tool without paid AI API keys. `AGENTS.md` and `SKILL.md` are advisory guidance—hard safety rests on Python orchestrators and database constraints.
