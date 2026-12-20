# Master Off-Page SEO — Universal AI Agent Skill (`Package B`)

[![Release](https://img.shields.io/github/v/release/mothe7/master-offpage-seo-skill)](https://github.com/mothe7/master-offpage-seo-skill/releases/tag/v0.1.0)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agents](https://img.shields.io/badge/AI%20Agents-Antigravity%20%7C%20Claude%20Code%20%7C%20Codex%20%7C%20Cursor-brightgreen)](#6-platform-specific-adapter-references)

**Master Off-Page SEO** is a standalone, platform-neutral **AI agent skill** for quality-first, multi-website off-page SEO orchestration—built for **Google Antigravity**, **Claude Code**, **OpenAI Codex**, **Cursor**, and custom LLM/MCP agents. It guides AI agents through backlink discovery, competitor gap analysis, 100-point platform scoring, spam risk detection, healthcare/editorial QA, human-approved submissions, and Google Sheets reporting without sacrificing safety.

### Quick Start (Clone & Validate)

```bash
git clone https://github.com/mothe7/master-offpage-seo-skill.git
python master-offpage-seo-skill/.agents/skills/master-offpage-seo/scripts/validate_skill.py --standalone --json
```

> **Important Scope Notice:** This **Universal AI Agent Skill Package (`Package B`)** contains the canonical skill (`SKILL.md`), progressive references (`operating-modes.md`, `quality-and-safeguards.md`, `categories-14.md`), standalone validator (`validate_skill.py`), generic integration specification (`GENERIC_AGENT_SPEC.md`), and platform adapter templates/docs (`antigravity`, `claude-code`, `codex`, `cursor`). It does **not** include the Python automation engine (`agents/`, `modules/`, `database/`, `integrations/`), pre-built databases, or any paid third-party AI/SEO API keys. To run database migrations, scoring, verification, reporting, or Google Sheets sync locally, install **Package A (Complete Portable Software Package)** or **Package C (Developer Source Package)**.

---

## 1. What the Skill Does

The skill instructs host AI agents on how to orchestrate the Master Off-Page SEO workflow safely across websites without sacrificing quality or bypassing human controls:
- Multi-website, multi-tenant data isolation (`tenant_id` + `website_id`)
- Discovery, competitor gap intelligence, 100-point platform scoring, and spam risk detection
- Evidence honesty (`DATA UNAVAILABLE`, `INSUFFICIENT`, `NOT APPLICABLE`, proxy caps vs verified metrics)
- Brief-aligned content drafting and healthcare/editorial safety verification
- Cryptographically bound human-approved submission workflows and on-demand backlink verification
- Read-only reporting and Google Sheets `v1.0.0` (`15` tabs, `6` Dashboard columns) sync conventions

---

## 2. The 14 Canonical Backlink Categories

1. `image-submission`
2. `blog-submission`
3. `search-engine-submission` *(strictly `INDEXING_ONLY`: never creates backlink equity or `Live Backlinks` rows)*
4. `guest-post`
5. `web-2.0`
6. `substack`
7. `bookmarking`
8. `classified`
9. `directory`
10. `secondary-social-media`
11. `business-listing`
12. `profile-creation`
13. `article-submission`
14. `press-release`

*(Defined in full inside `.agents/skills/master-offpage-seo/references/categories-14.md`.)*

---

## 3. Supported Operating Modes

- **`RESEARCH` (Default):** Discovery, competitor research, quality & spam audit, on-demand verification, reporting, and Google Sheets sync. Submissions and publishing are strictly blocked.
- **`CONTENT_PREP`:** Master brief intake, publisher requirement checks, original content drafting, duplicate/healthcare QA, and append-only draft storage (`PENDING` human approval; post-approval edits invalidate prior approval).
- **`CREATION`:** Allowed **only** upon explicit user request **and** verified per-item `human_approved = true` with matching `SubmissionApprovalBindingRecord`. Never bypasses CAPTCHAs, OTP, logins, moderation, or `do_not_contact` outreach flags.

---

## 4. Prerequisites

- **Standalone Skill Use (Package B only):**
  - Any compatible AI coding agent or prompt environment (Antigravity, Claude Code, OpenAI Codex, Cursor, or custom agent following `platform-adapters/GENERIC_AGENT_SPEC.md`).
  - **Optional (for running `validate_skill.py --standalone` locally):** Python `3.11+` (`PyYAML` optional; stdlib fallback built in unless `--strict-deps` is passed).
- **Executing the Automation Engine (Package A / C):**
  - Installed `.venv` from `install.ps1` (Windows) or `install.sh` (macOS/Linux) with Python `3.11+` and runtime dependencies.
  - Optional Google Cloud OAuth Desktop client JSON when explicitly connecting live Google Sheets/Drive/GSC. Zero paid SEO or LLM APIs are required.

---

## 5. Standalone Skill Installation

Canonical skill directory: `.agents/skills/master-offpage-seo/` (must preserve exact directory layout):

```text
master-offpage-seo/
├── SKILL.md
├── references/
│   ├── operating-modes.md
│   ├── quality-and-safeguards.md
│   └── categories-14.md
└── scripts/
    └── validate_skill.py
```

To install standalone into any workspace:
1. Copy the entire `master-offpage-seo/` folder into your workspace's `.agents/skills/master-offpage-seo/` (or platform-specific skill folder — see Section 6).
2. Read `platform-adapters/GENERIC_AGENT_SPEC.md` if integrating with a custom LLM, MCP server, or CLI agent.
3. Run standalone validation (see Section 7).

---

## 6. Platform-Specific Adapter References

Canonical source of truth always stays `.agents/skills/master-offpage-seo/SKILL.md`. Do **not** fork or edit divergent copies of rules across platforms:

- **Google Antigravity:** [`platform-adapters/antigravity/README.md`](platform-adapters/antigravity/README.md) *(natively discovers `.agents/skills/master-offpage-seo/SKILL.md`)*
- **Claude Code:** [`platform-adapters/claude-code/README.md`](platform-adapters/claude-code/README.md) *(uses `install.ps1` / `install.sh` or `adapter-sync` into `.claude/skills/master-offpage-seo` plus optional `CLAUDE.md.template`)*
- **OpenAI Codex:** [`platform-adapters/codex/README.md`](platform-adapters/codex/README.md) *(natively discovers `.agents/skills/` + optional `AGENTS.md.template`)*
- **Cursor:** [`platform-adapters/cursor/README.md`](platform-adapters/cursor/README.md) *(discovers `.agents/skills/` + optional `.cursor/rules/master-offpage-seo.mdc.template`)*
- **Generic / Custom Agents:** [`platform-adapters/GENERIC_AGENT_SPEC.md`](platform-adapters/GENERIC_AGENT_SPEC.md)

---

## 7. Validation Instructions

### Standalone Skill Validation (No Full Repository Needed)
```bash
# Works from an isolated skill copy without config/, database/, modules/, integrations/, or agents/
python .agents/skills/master-offpage-seo/scripts/validate_skill.py --standalone --json
# Add --strict-deps if PyYAML is installed and required
```

### Full-Repository Validation (Inside Package A / Package C)
```bash
# Windows (PowerShell)
.\.venv\Scripts\python.exe .agents\skills\master-offpage-seo\scripts\validate_skill.py --check-mirrors --strict-deps

# macOS / Linux (POSIX)
./.venv/bin/python .agents/skills/master-offpage-seo/scripts/validate_skill.py --check-mirrors --strict-deps
```

---

## 8. Updating the Skill Safely

1. Replace files inside `.agents/skills/master-offpage-seo/` from the newer canonical release while keeping `SKILL.md`, `references/*.md`, and `scripts/validate_skill.py` in sync.
2. Re-run `validate_skill.py --standalone` (or full-repo `--check-mirrors --strict-deps`).
3. Inside Package A / C, run read-only dry-run parity checks before updating mirrors (`master-offpage-seo adapter-sync --target claude-skill --dest ./.claude/skills/master-offpage-seo`), which never overwrites customized `CLAUDE.md`, `AGENTS.md`, or `.cursor/rules/` files unless you explicitly supply `--apply --force`.

---

## 9. Safety and Approval Requirements

- Markdown skill instructions are **guidance only**; deterministic enforcement lives in the Python orchestrators and database `CheckConstraint`s of Package A / C.
- All submission, outreach, paid placement, and publication steps remain **human-approval-gated**.
- Healthcare/medical drafts prohibit unsupported cure, treatment, statistical, or outcome claims and require human review.
- `do_not_contact` outreach blocks and `search-engine-submission` (`INDEXING_ONLY`) boundaries must never be bypassed.

---

## 10. Known Limitations

- Standalone Package B cannot initialize SQLite databases, run Alembic migrations, score platforms, verify backlinks, or sync Google Sheets by itself without installing Package A or Package C.
- Antigravity workspace discovery and offline CLI/validator/adapter parity scripts have been tested in this repository; live `Claude Code`, `OpenAI Codex CLI`, and `Cursor` IDE interactive sessions, native macOS/Linux runtimes, and live Google/publisher APIs have **not** been tested live.

---

## 11. Frequently Asked Questions (FAQ)

- **Which AI coding agents support this SEO skill?**
  Google Antigravity, Claude Code, OpenAI Codex, Cursor, and any custom agent or MCP server following [`platform-adapters/GENERIC_AGENT_SPEC.md`](platform-adapters/GENERIC_AGENT_SPEC.md).
- **Does it automatically submit backlinks or bypass CAPTCHAs?**
  No. `RESEARCH` is the default mode, and `CREATION` requires explicit user request plus per-item `human_approved = true` binding. CAPTCHAs, OTPs, logins, moderation, and `do_not_contact` flags are never bypassed.
- **Does it require paid SEO or LLM API keys?**
  No. Standalone Package B requires zero paid API keys.

---

## 12. Contributing & Support

- **Issues & Pull Requests:** Found a bug or want to improve a platform adapter? Open an issue or PR at [mothe7/master-offpage-seo-skill](https://github.com/mothe7/master-offpage-seo-skill).
- **Support the Project:** If this skill saves you time, consider starring the repository or sponsoring via [GitHub Sponsors](https://github.com/sponsors/mothe7).

