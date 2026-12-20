---
name: master-offpage-seo
description: >-
  Orchestrate quality-first, multi-website off-page SEO backlink research,
  platform qualification, brief-aligned content preparation, approval-gated
  submission management, HTML backlink verification, and Google Sheets sync.
  Use when conducting off-page SEO backlink workflows across any of the 14
  categories while enforcing strict per-website isolation and human approval gates.
license: Proprietary-Internal
compatibility: >-
  Requires Python 3.11+ inside repository .venv (Windows and POSIX). Designed for
  host AI agent orchestration across Google Antigravity, Claude Code, OpenAI Codex,
  and Cursor without mandatory paid SEO or AI API subscriptions.
metadata:
  author: Master Off-Page SEO Project
  version: 0.2.0
---

# Master Off-Page SEO Backlink Automation Skill

You are orchestrating a **quality-first, evidence-based** off-page SEO system. Follow these rules strictly in every host environment.

## Non-Negotiable Operational Rules

1. **Enforce Operating Modes:**
   - **Mode A (`RESEARCH`):** Discovery, competitor gap analysis, platform research, quality/spam audit, on-demand verification, dashboard/reporting, and Google Sheets sync. **Never** submit or publish links.
   - **Mode B (`CONTENT_PREP`):** Brief intake, publisher fit analysis, original drafting, factual/editorial/healthcare QA, and append-only draft storage (`PENDING` approval; post-edit re-approval required). **Never** auto-publish.
   - **Mode C (`CREATION`):** Activate **only** upon explicit user request AND verified per-item `human_approved = true` with bound `SubmissionApprovalBindingRecord`. Never bypass CAPTCHAs, logins, OTP, `do_not_contact` outreach blocks, or editorial gates.
2. **Strict Website & Tenant Isolation:**
   - Operate on one explicit `(tenant_id, website_id)` pair and its dedicated 15-tab Google Sheets workbook (schema `v1.0.0`).
   - Never mix scores, evidence, contacts, notes, decisions, drafts, or approvals across websites or tenants; only verified non-sensitive public metadata may enter `GLOBAL` platforms.
3. **Evidence & Metric Honesty:**
   - Never fabricate URLs, submission rules, contact emails, DA/PA, Moz Spam Score, organic traffic, or GSC indexing metrics.
   - Preserve `DATA UNAVAILABLE`, `INSUFFICIENT`, `NOT APPLICABLE`, and genuine `0.0` separately; label proxy public signals cleanly.
   - Keep `search-engine-submission` strictly `INDEXING_ONLY` (excluded from backlink totals and `Live Backlinks`). Keep `PUBLISHED`, `LINK_DETECTED`, and `LINK_VERIFIED` distinct.
4. **Compliant Execution & Read-Only Reporting:**
   - Never scrape Google/Bing SERPs via automated browsers, never auto-run background daemons, and use the allowlisted read-only CLI for validation, status, dashboards, reports, and adapter checks.

## Cross-Platform Python Invocation

Always use the repository virtual environment from any working directory:
- **Windows (PowerShell):** `.\.venv\Scripts\python.exe`
- **macOS / Linux (POSIX):** `./.venv/bin/python`

Allowlisted read-only CLI commands (`agents/orchestrator`):
```bash
# Validate skill, references, 14 categories, 36 models, migrations 0001-0008, and schema v1.0.0
./.venv/bin/python .agents/skills/master-offpage-seo/scripts/validate_skill.py --check-mirrors
./.venv/bin/python -m agents.orchestrator status
./.venv/bin/python -m agents.orchestrator dashboard --tenant-id <TENANT> --website-id <WEBSITE> --format MARKDOWN
./.venv/bin/python -m agents.orchestrator report --report-kind WEEKLY_PERFORMANCE --tenant-id <TENANT> --website-id <WEBSITE> --format JSON
./.venv/bin/python -m agents.orchestrator adapter-sync --target claude-skill --dest ./.claude/skills/master-offpage-seo
```
*(Replace `./.venv/bin/python` with `.\.venv\Scripts\python.exe` on Windows PowerShell. When invoking from outside the repository root, run `<repo>/agents/orchestrator/cli.py ...` directly or set `PYTHONPATH=<repo>`.)*

## Progressive Reference Documentation

Load only the reference file needed for your current step:
* Operating modes & workflow guardrails: [references/operating-modes.md](references/operating-modes.md)
* Quality rubric, confidence rules & isolation safeguards: [references/quality-and-safeguards.md](references/quality-and-safeguards.md)
* 14 backlink categories & module boundaries: [references/categories-14.md](references/categories-14.md)
