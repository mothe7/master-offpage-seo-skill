# Claude Code Platform Adapter

Canonical source of truth remains `.agents/skills/master-offpage-seo/`. Claude Code requires mirroring or installing into Claude-specific discovery paths.

## Installation Path, Discovery & Safeguards
* **Install Location:** Project skill mirror at `.claude/skills/master-offpage-seo/` (or user-scoped `~/.claude/skills/master-offpage-seo/`), plus optional root `CLAUDE.md` from `CLAUDE.md.template`.
* **Files Copied:** Canonical `SKILL.md`, `references/*.md`, and `scripts/validate_skill.py` (never copied manually with divergent edits; use `install.ps1` / `install.sh` / `adapter-sync`). Optional `CLAUDE.md.template` copied cleanly only on explicit apply.
* **Agent Discovery & Safeguard Communication:** Per Claude Code docs, `.claude/skills/<skill-name>/SKILL.md` exposes the skill while `CLAUDE.md` reinforces `RESEARCH` defaults, `(tenant_id, website_id)` isolation, and `human_approved = true` requirements. Python/DB checks remain the authoritative enforcement boundary.
* **Python Engine Invocation:** `.\launch.ps1 <cmd>` (Windows) / `./launch.sh <cmd>` (POSIX), `master-offpage-seo`, or `.\.venv\Scripts\python.exe -m agents.orchestrator` / `./.venv/bin/python -m agents.orchestrator`.
* **Validate Installation & Parity:**
  - Parity check (dry-run): `./platform-adapters/claude-code/install.sh --dest ./.claude/skills/master-offpage-seo`
  - Standalone skill check on mirror: `python .claude/skills/master-offpage-seo/scripts/validate_skill.py --standalone --json`
  - Full repo parity check: `master-offpage-seo validate-skill --check-mirrors --strict-deps`

## Safe Dry-Run Inspection & Explicit Installation & Updates

All installers default to **dry-run/check mode**, require an **explicit destination**, and never silently overwrite existing `CLAUDE.md` or user-modified mirror files. Add `--apply --force` only when intentionally replacing modified mirror files during an upgrade.

### Windows (PowerShell)
```powershell
# 1. Dry-run parity check (safe, zero writes)
.\platform-adapters\claude-code\install.ps1 -Destination .\.claude\skills\master-offpage-seo
# (If PowerShell ExecutionPolicy restricts .ps1 scripts, run: powershell -ExecutionPolicy Bypass -File .\platform-adapters\claude-code\install.ps1 -Destination .\.claude\skills\master-offpage-seo)

# 2. Explicit apply (only creates missing files or aborts on conflict unless -Force is passed)
.\platform-adapters\claude-code\install.ps1 -Destination .\.claude\skills\master-offpage-seo -Apply

# 3. Optional CLAUDE.md template dry-run check
.\.venv\Scripts\python.exe -m agents.orchestrator adapter-sync --target claude-md --dest .\CLAUDE.md
```

### macOS / Linux (POSIX)
```bash
# 1. Dry-run parity check (safe, zero writes)
./platform-adapters/claude-code/install.sh --dest ./.claude/skills/master-offpage-seo

# 2. Explicit apply
./platform-adapters/claude-code/install.sh --dest ./.claude/skills/master-offpage-seo --apply

# 3. Optional CLAUDE.md template dry-run check
./.venv/bin/python -m agents.orchestrator adapter-sync --target claude-md --dest ./CLAUDE.md
```

## Compatibility Status
* **Verified Behavior:** Template integrity, SHA-256 parity checking, dry-run conflict detection, and Windows/POSIX script syntax & orchestrator CLI invocation are verified locally in the repository `.venv`.
* **Documentation-Based Behavior:** Per Claude Code documentation, Claude Code discovers project skills under `.claude/skills/<skill-name>/SKILL.md` and persistent project memory in `CLAUDE.md`.
* **Not Tested Live:** Live Claude Code CLI execution, automatic skill triggering, `/master-offpage-seo` slash-command invocation, and Claude Code hooks were not executed live in this environment.
* **Unsupported Features & Adapter Requirements:** Claude Code does not natively scan `.agents/skills/` without mirroring into `.claude/skills/` or referencing `.agents/skills/master-offpage-seo/SKILL.md` from `CLAUDE.md`. Claude Pro interactive web/desktop plans do not provide programmatic API keys; Python orchestrators run locally without paid AI API keys. `CLAUDE.md` and `SKILL.md` are non-deterministic instructions—deterministic safety relies on Python/DB gates.
