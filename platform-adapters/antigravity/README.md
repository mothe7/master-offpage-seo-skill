# Google Antigravity Platform Adapter

Google Antigravity natively discovers the canonical universal skill without copying or mirroring files.

## Discovery, Installation & Validation
* **Install Location:** `.agents/skills/master-offpage-seo/` in the project workspace (or global user Antigravity skills directory when installed standalone via Package B).
* **Files Required:** Copy or keep `.agents/skills/master-offpage-seo/` (`SKILL.md`, `references/*.md`, `scripts/validate_skill.py`) intact; no extra adapter mirror or duplicate copy is needed.
* **Agent Discovery:** Antigravity scans `.agents/skills/*/SKILL.md` frontmatter automatically and loads `references/` progressively on demand.
* **Python Engine Invocation:**
  - Windows: `.\launch.ps1 status` (or `.\.venv\Scripts\master-offpage-seo.exe status` / `.\.venv\Scripts\python.exe -m agents.orchestrator status`)
  - POSIX: `./launch.sh status` (or `./.venv/bin/master-offpage-seo status` / `./.venv/bin/python -m agents.orchestrator status`)
* **Safeguard Communication:** `SKILL.md` and `references/operating-modes.md` communicate `RESEARCH` (default), `CONTENT_PREP`, and `CREATION` human-approval gates; deterministic enforcement always stays inside Python orchestrators and database `CheckConstraint`s.
* **Validate Installation:**
  - Full repo: `.\.venv\Scripts\python.exe .agents\skills\master-offpage-seo\scripts\validate_skill.py --check-mirrors --strict-deps`
  - Standalone skill copy: `python .agents/skills/master-offpage-seo/scripts/validate_skill.py --standalone --json`
* **Safe Update:** Replace `.agents/skills/master-offpage-seo/` from a verified release and re-run `validate_skill.py`. Zero user configuration files are overwritten.

## Compatibility Status
* **Verified Behavior:** Antigravity workspace discovery of `.agents/skills/master-offpage-seo/SKILL.md` and local shell execution inside `.venv` (`validate_skill.py`, `pytest`, and `master-offpage-seo` / `python -m agents.orchestrator` allowlisted commands) are directly verified in this workspace.
* **Documentation-Based Behavior:** Progressive disclosure loads YAML frontmatter metadata first and loads `SKILL.md` + `references/` on demand.
* **Not Tested Live:** Live external Google OAuth Desktop / Google Sheets API / GSC / live publisher submission flows (kept offline and gated).
* **Unsupported Features & Adapter Requirements:** Antigravity markdown skill instructions alone are guidance; all hard operating-mode, human-approval, and tenant-isolation controls are enforced deterministically by Python orchestrators and database `CheckConstraint`s. No file copying or separate workspace adapter file is needed.
