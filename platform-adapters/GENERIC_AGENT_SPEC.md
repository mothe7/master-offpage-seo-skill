# Generic AI Agent Integration Specification

This specification defines how any AI agent, orchestration runtime, LLM host, MCP wrapper, or CLI agent integrates safely with the **Master Off-Page SEO Backlink Automation Agent** independently of vendor-specific platforms (Google Antigravity, Claude Code, OpenAI Codex, Cursor, or custom runtimes).

Canonical skill source of truth: `.agents/skills/master-offpage-seo/SKILL.md` and its `references/` directory.

---

## A. Agent Responsibilities

Any host agent operating this system **must**:

1. **Read and obey the canonical skill first:**
   - Load `.agents/skills/master-offpage-seo/SKILL.md`.
   - Load progressive references as needed:
     - `references/operating-modes.md`
     - `references/quality-and-safeguards.md`
     - `references/categories-14.md`
2. **Enforce operating modes strictly:**
   - **`RESEARCH` (Default):** Discovery, competitor gap research, platform qualification, quality/spam audit, on-demand verification/monitoring, read-only reporting, and Google Sheets sync. Never submit, publish, or conduct outreach.
   - **`CONTENT_PREP`:** Brief generation, publisher requirement analysis, original drafting, factual/healthcare QA, and append-only versioning (`PENDING` approval). Never auto-approve or auto-publish.
   - **`CREATION`:** Activated only on explicit human request **and** database-verified per-item `human_approved = true` with matching SHA-256 `SubmissionApprovalBindingRecord`.
3. **Use allowlisted CLI commands and documented Python interfaces:**
   - Never bypass Python orchestrators, repositories, or `CheckConstraint`s by writing raw SQL or undocumented mutations.
4. **Maintain evidence & metric honesty:**
   - Record missing third-party SEO/GSC metrics as `DATA UNAVAILABLE` (never `0` or fabricated estimates).
   - Keep `search-engine-submission` strictly `INDEXING_ONLY` (excluded from backlink counts and `Live Backlinks`).
   - Keep `PUBLISHED`, `LINK_DETECTED`, and `LINK_VERIFIED` strictly distinct.
5. **Enforce tenant and website isolation:**
   - Scope every query, report, evaluation, content version, submission, and Google Sheets workbook strictly by `(tenant_id, website_id)`.

---

## B. Python Engine Integration

### 1. Locating the Installed Software
An agent running inside or alongside **Package A (Complete Portable Software Package)** or **Package C (Developer Source Package)** locates the engine root as the directory containing:
- `pyproject.toml` (`name = "master-offpage-seo-agent"`)
- `.venv/` (project-local Python 3.11+ virtual environment)
- `.agents/skills/master-offpage-seo/SKILL.md`

Platform executable paths:
- **Windows:** `.\.venv\Scripts\master-offpage-seo.exe` (or `.\launch.ps1 ...`, or `.\.venv\Scripts\python.exe -m agents.orchestrator ...`)
- **macOS / Linux:** `./.venv/bin/master-offpage-seo` (or `./launch.sh ...`, or `./.venv/bin/python -m agents.orchestrator ...`)

### 2. Invoking the Allowlisted CLI
All CLI commands accept flags strictly through argument vectors (never shell-interpolated strings):

```bash
master-offpage-seo status [--database-url <URL>]
master-offpage-seo validate-skill [--standalone] [--check-mirrors] [--strict-mirrors] [--strict-deps] [--json]
master-offpage-seo init-db (--db-path <PATH> | --database-url <URL>) [--confirm]
master-offpage-seo backup --source <SQLITE_DB> --dest <DEST_PATH> [--overwrite] [--snapshot-dir]
master-offpage-seo dashboard --tenant-id <TENANT> --website-id <WEBSITE> --format <JSON|CSV|MARKDOWN|HTML> [--mode RESEARCH]
master-offpage-seo report --report-kind <REPORT_KIND> --tenant-id <TENANT> --website-id <WEBSITE> --format <JSON|CSV|MARKDOWN|HTML>
master-offpage-seo adapter-sync --target <TARGET> --dest <DEST_PATH> [--apply] [--force] [--strict] [--json]
```

### 3. Interpreting JSON Output & Exit Codes
- **Exit code `0`:** Operation succeeded cleanly. Machine-readable commands (`status`, `init-db`, `backup`, `--json`, `--format JSON`) emit UTF-8 JSON to stdout.
- **Exit code `1`:** Validation failure (`validate-skill` found structural, schema, dependency, or strict mirror errors). Inspect stderr / JSON `"errors"`.
- **Exit code `2`:** Policy/safety refusal or invalid usage (missing DB on read-only commands, implicit dev DB creation refusal, cross-tenant/website mismatch, existing backup conflict without `--overwrite`, adapter conflict without `--apply --force`, disallowed command).

### 4. Documented Python Engine Interfaces
When higher-level orchestration workflows run in Python inside the project `.venv`, agents must use the documented domain facades and orchestrators rather than raw ORM mutations:
- **Read-Only Reporting:** `agents.reporting.DashboardAndReportingFacade` (`read_only_session_scope`) — **always read-only**.
- **Research-Only Workflows (`RESEARCH`):** `agents.discovery.CentralDiscoveryOrchestrator`, `agents.competitor.CompetitorIntelligenceOrchestrator`, `modules.scoring.CentralScoringEngine`, `agents.verification.BacklinkVerificationEngine`, `agents.monitoring.BacklinkMonitoringOrchestrator` (on-demand only; zero daemons).
- **Content Prep (`CONTENT_PREP`):** `agents.content.ContentPreparationOrchestrator` — writes append-only drafts requiring human review; never auto-approves.
- **Approval-Gated Submission (`CREATION`):** `agents.submission.SubmissionManagementOrchestrator` + `SubmissionSafetyGate` — requires explicit human authorization and cryptographic `SubmissionApprovalBindingRecord`.
- **Google Sheets Sync:** `integrations.google_sheets.SheetsSyncEngine` (lease-locked, read-back verified, human-protected columns preserved).

---

## C. Tool Access and Safety

Host environments wrapping this system **must enforce**:
1. **No arbitrary shell or Python execution:** Never run `python -c ...`, `eval`, arbitrary script injection, or unallowlisted CLI verbs via automated agent dispatch.
2. **No unrestricted filesystem access:** Read/write operations belong only inside explicitly scoped project/workspace paths and explicit backup/export paths. Never inspect or exfiltrate unrelated host files.
3. **No automatic external submissions, publishing, or outreach:** Submission providers default to `NullSubmissionProvider` (`MANUAL_ONLY`/`UNCONFIGURED`), pausing at `REQUIRES_MANUAL_INTERVENTION`.
4. **No credential extraction or token inspection:** Never read, print, or log `.env`, `secrets/`, `client_secret*.json`, `oauth_token*.json`, service-account JSONs, or database passwords (`redact_database_url` and `redact_sensitive_mapping` protect status/exports).
5. **No safety bypasses:** Never bypass `robots.txt`, SSRF IP checks, CAPTCHAs, OTPs, login walls, rate limits, publisher moderation, or `do_not_contact` outreach flags. Never run automated Google/Bing SERP scrapers or unauthorized background daemons.

---

## D. Human Approval Protocol

Human authorization is **mandatory** and **granular** before any external side effect:

| Action Category | Required Prerequisite & Binding | Invalidating Event |
|---|---|---|
| **Content Preparation (`CONTENT_PREP`)** | Content brief generated & human-reviewed; drafts saved as `PENDING_HUMAN_APPROVAL` (`ApprovalStatus = PENDING`). | Post-approval edit appends a new `ContentDraftVersionRecord` and invalidates prior `HumanApproval`. |
| **External Content Submission (`CREATION`)** | Explicit user instruction **plus** `human_approved = true` on `Submission` **plus** matching `SubmissionApprovalBindingRecord` (`binding_sha256` over tenant, website, opportunity, platform, normalized destination URL, category, asset, approved version ID, and content SHA-256). | Any edit to draft content, destination URL, or target mismatch reverts state to `AWAITING_HUMAN_APPROVAL`. |
| **Paid Placements** | Separate explicit `PAID_PLACEMENT_AUTHORIZATION` confirmation. | Missing/revoked paid authorization blocks execution. |
| **Outreach / Contact-Based Flows** | Contact-level `do_not_contact` must be `False`; explicit human approval per recipient/message. | `do_not_contact = True` blocks outreach permanently unless explicitly updated by human. |
| **Live Publication (`PUBLISHED`)** | Transport submission alone reaches `SUBMITTED_AWAITING_REVIEW` only. `PUBLISHED` requires Checkpoint 11 public-page HTML inspection (`HtmlBacklinkInspector`), separate from `LINK_DETECTED` and `LINK_VERIFIED`. | Soft-404, missing target URL, or unverified page status prevents `PUBLISHED`. |
| **Google Sheets Guarded Overrides** | Unverified external edits on guarded Sheet columns raise `EXTERNAL_CHANGE_DETECTED` (`actor="UNKNOWN"`) and never auto-create `HumanApproval`; confirmed only via explicit `CONFIRMED_HUMAN_OVERRIDE`. | Any remote divergence from `SyncBaseline`. |

---

## E. Generic Integration Compatibility

| Host Agent Architecture | Integration Pattern | Current Verification Status |
|---|---|---|
| **LLM-Based Coding / Workspace Agents** | Load `.agents/skills/master-offpage-seo/SKILL.md` as system/project skill instructions, load `references/*.md` on demand, and invoke `master-offpage-seo` CLI / `launch.ps1` / `launch.sh` via shell tool. | **Implemented & verified offline** for Antigravity workspace discovery and adapter file parity; live Claude Code / Codex / Cursor LLM sessions are **documentation-based / not live-tested**. |
| **MCP-Compatible Agents** | Wrap strictly the allowlisted `master-offpage-seo` CLI commands or read-only Python facades (`DashboardAndReportingFacade`) behind schema-validated MCP tools without exposing arbitrary Python execution or credential paths. | **Architectural guidance only** — no built-in MCP server binary is bundled or tested in this package. |
| **CLI-Based / Automation Agents** | Invoke `launch.ps1` (Windows) or `launch.sh` (macOS/Linux) with `--format JSON` outputs and exit-code branching (`0`/`1`/`2`). | **CLI & Windows launcher verified locally**; POSIX launcher verified via POSIX `sh -n` and Git Bash simulation (native macOS/Linux host not tested). |
| **Future AI Platforms** | Point platform skill/rule loader at `.agents/skills/master-offpage-seo/` or generate a read-only adapter wrapper via `agents.orchestrator.adapters`, preserving Python/DB engines as deterministic enforcement authority. | **Designed for forward compatibility** cleanly without duplicating business logic. |
