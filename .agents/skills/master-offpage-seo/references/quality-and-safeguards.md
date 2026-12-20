# Quality Rubric, Confidence Safeguards & Isolation Rules

## 100-Point Opportunity Scoring Rubric
* Topical relevance: 25 pts
* Editorial quality: 20 pts
* Organic traffic quality (or labeled public visibility signals): 15 pts
* Domain & page authority evidence (or labeled public legitimacy signals): 15 pts
* Dofollow eligibility: 15 pts *(excluded as `NOT APPLICABLE` for `search-engine-submission` `INDEXING_ONLY` category)*
* Page quality & indexability: 10 pts

## Missing SEO Metrics, Proxy Boundaries & Confidence Rules
* When no verified paid SEO provider or supplied metric is configured, `DA`, `PA`, and `Moz Spam Score` must be recorded as `DATA UNAVAILABLE`—never `0` and never estimated.
* Missing factors are excluded from the normalized total score denominator rather than silently treated as `0`, lowering `evidence_coverage_pct` cleanly.
* Alternative public legitimacy and visibility signals must be explicitly labeled as proxy signals (capped at `66.67%` / `10 of 15` points for authority/traffic) and never presented as verified DA/PA or measured organic traffic.
* Preserve `raw_score`, `normalized_score`, `evidence_coverage_pct`, and four-tier `confidence_level` separately:
  * **`HIGH`:** `coverage >= 80%`, `>= 2` valid evidence items, `>= 2` direct fresh non-contradictory items, zero unresolved conflicts, zero stale evidence.
  * **`MEDIUM`:** `50% <= coverage < 80%`, OR `coverage >= 80%` lacking `>= 2` direct fresh clean items, OR conflicting evidence, OR stale evidence.
  * **`LOW`:** `25% <= coverage < 50%` and `>= 2` valid items.
  * **`INSUFFICIENT`:** `coverage < 25%` OR `< 2` valid evidence items.
* Preserve conflicting evidence as separate immutable records with provenance; stale evidence blocks `QUALIFIED` and triggers `REEVALUATION_REQUIRED`.

## Spam Rules & 8-Priority Decision Router
* Hard rejections (`P1–P8`, `B2` cross-domain canonical hijack, `C1` automation bursts, `C2` `do_not_contact` violation, `C5` gate bypass) override any numerical score; weak single heuristics route to `MANUAL_REVIEW`, and missing/low DA/PA never triggers spam.
* Deterministic Decision Router Precedence:
  1. Hard rejection -> `DISQUALIFIED`
  2. Stale evidence -> `REEVALUATION_REQUIRED`
  3. `INSUFFICIENT` confidence -> `INSUFFICIENT_EVIDENCE`
  4. `HIGH` confidence with normalized score `< 50` -> `DISQUALIFIED`
  5. Unresolved conflicts or explicit manual-review reasons/warnings -> `MANUAL_REVIEW`
  6. `LOW` or `MEDIUM` confidence -> `MANUAL_REVIEW`
  7. `HIGH` confidence with normalized score `50` to `< 70` -> `MANUAL_REVIEW`
  8. `HIGH` confidence with normalized score `>= 70` and zero blocking conditions -> `QUALIFIED` *(requires explicit Mode B/C human approval before any submission)*

## Data Isolation, Extraction Boundaries & Indexing Rule
* Only verified, non-sensitive public platform metadata may enter the `GLOBAL` platform catalogue. All website-specific scores, evidence items, contacts, notes, decisions, and approvals remain strictly isolated by `(tenant_id, website_id)`.
* `search-engine-submission` is strictly `INDEXING_ONLY`: never predicts `Dofollow` and never creates backlink equity credits.
* Static HTML extraction (`HtmlEvidenceExtractor`) runs strictly offline against SSRF-validated `FetchResult` payloads without executing JavaScript, rendering pages, or auto-following extracted links; static CSS hidden-link heuristics and `>50` outbound commercial domains route to `MANUAL_REVIEW` rather than automatic hard rejection, and metadata/JSON-LD/editorial phrases alone never inflate quality scores.

## Persistence, Qualification Mapping & Sheets Override Safeguard
* Immutable historical evaluations live in `quality_evaluations` (`QualityEvaluationRecord`), while `WebsitePlatformEvaluation` and `BacklinkOpportunity` hold controlled latest-state projections only and never overwrite historical runs or human-controlled fields (`human_decision`, `human_notes`, `do_not_contact`, `HumanApproval`).
* `DATA UNAVAILABLE`, `INSUFFICIENT`, and `NOT APPLICABLE` factor states remain strictly distinct from genuine numeric `0.0` in DB storage and Sheets transport; `QUALIFIED` maps to `"Qualified"` by default (never an arbitrary `>= 85` `"Premium"` threshold), and `INDEXING_ONLY` remains `"Manual Review"`.
* Google Sheets v`1.0.0` dropdowns (`HIGH`/`MEDIUM`/`LOW`) receive DB `INSUFFICIENT` mapped as `"LOW"` solely in outbound transport; unchanged remote `"LOW"` preserves DB `"INSUFFICIENT"`. Any remote change differing from `SyncBaseline` on guarded evaluation columns (`scoring_confidence`, `qualification_band`, `hard_reject_flag`) raises an unresolved `EXTERNAL_CHANGE_DETECTED` conflict logged with `actor="UNKNOWN"`, preserves the remote cell and DB confidence without creating `HumanApproval`, and converts to `CONFIRMED_HUMAN_OVERRIDE` only upon explicit identified operator confirmation.

## Discovery Safeguards & Multi-Source Provenance (Checkpoint 7)
* Discovery executes strictly in `RESEARCH` mode (enforced in `DiscoveryRequest`, `CentralDiscoveryOrchestrator`, `DiscoveryRepository`, and DB constraint `ck_dr_research_only`), never auto-follows extracted links, never scrapes Google/Bing SERPs, and never creates accounts, submits forms, publishes content, or conducts outreach.
* Malformed, unsafe, and SSRF-blocked URLs are rejected pre-fetch and preserved in `discovery_candidates` with `raw_url` and `normalized_url = NULL` via partial unique index `uq_dc_t_w_url_cat_nonnull`; valid multi-source discoveries merge into `discovery_sources_json` with `first_discovered_at`/`last_seen_at` history without duplicating `BacklinkOpportunity` records.
* Configured vs unconfigured discovery providers remain strictly separate (`UnconfiguredSearchAPIProvider` is never counted as a successful discovery source), while user-supplied seeds and tenant-isolated internal platform catalogue entries work cleanly without paid APIs.

## Competitor Intelligence Safeguards (Checkpoint 8)
* Competitor ingestion and analysis execute strictly in `RESEARCH` mode (`CompetitorProfileInput`, `CompetitorImportRequest`, `CompetitorAnalysisRequest`, `CompetitorIntelligenceRepository`, `CompetitorIntelligenceOrchestrator`, and DB constraint `ck_car_research_only`) with zero autonomous submissions, outreach, account creation, or `HumanApproval` writes.
* Competitor referring links are treated strictly as research leads (`is_replicable_guaranteed = False`) with zero ranking, PageRank, or authority promises; multi-competitor overlap can assist triage priority ONLY and NEVER overrides central spam hard rejections or `INDEXING_ONLY` exclusions (`search-engine-submission`).
* Competitor intelligence metrics preserve `MetricProvenanceKind` (`VERIFIED_PROVIDER`, `USER_SUPPLIED`, `ESTIMATE`, `DATA_UNAVAILABLE`) without fabricating missing metrics; Google Sheets sync updates existing v`1.0.0` `Competitors`, `Platform Database`, and `Opportunity Tracker` tabs without adding new tabs/headers or overwriting human `notes`, `human_decision`, `human_notes`, or `do_not_contact`.

## Content Preparation Safeguards (Checkpoint 9)
* Content briefs, generation, validation, versioning, and approval operate strictly in `CONTENT_PREP` (`Mode B`) within `(tenant_id, website_id)` boundaries; never auto-approve, publish, submit, outreach, or create accounts, and report `AI_PROVIDER_UNCONFIGURED` cleanly rather than fabricating drafts when no `AIProvider` is configured.
* Platform rules default to `REQUIREMENTS_UNVERIFIED` without assuming `Dofollow`; `search-engine-submission` generates `INDEXING_ONLY` metadata only; near-duplicate detection (normalized SHA-256 + 5-word shingles) blocks cross-publisher content reuse within a website without mixing websites.
* Healthcare and medical content enforces `healthcare_safety_mode`, compares claims strictly against `approved_claims` / `approved_source_materials`, preserves required disclaimers, blocks unsupported cure/treatment/prevention/statistical claims, and requires explicit human review; post-approval edits append a new immutable `ContentDraftVersionRecord` and invalidate the prior `HumanApproval`.

## Submission Management Safeguards (Checkpoint 10)
* Mode C (`CREATION`) submission execution requires an active `SubmissionApprovalBindingRecord` (`binding_sha256`) matching the exact tenant, website, opportunity, platform, normalized destination URL, category, content asset, and latest approved `ContentDraftVersionRecord`; post-approval edits immediately invalidate approval (`AWAITING_HUMAN_APPROVAL`).
* `do_not_contact` blocks outreach and contact-based submissions ONLY without blocking unrelated non-contact content submissions; `robots.txt` crawl permissions never grant submission authorization (`PlatformSubmissionPolicy` verified separately); paid placements require separate `PAID_PLACEMENT_AUTHORIZATION`.
* Unconfigured or manual-only providers (`NullSubmissionProvider`) report `UNCONFIGURED`/`MANUAL_ONLY` cleanly and pause to `REQUIRES_MANUAL_INTERVENTION` (login, CAPTCHA, OTP, or manual confirmation never bypassed and never faked as submitted).
* Successful API/form submission receipts transition strictly to `SUBMITTED_AWAITING_REVIEW` (`"Submitted"` / `"Pending Approval"`), **never** `PUBLISHED`; live `PUBLISHED` status and `LiveBacklink` creation remain exclusively gated by Checkpoint 11 verification.
* `search-engine-submission` executes strictly as `INDEXING_ONLY` (`asset_id=None` supported, `creates_backlink_equity=False`, zero `LiveBacklink` records); `SubmissionTrackerSyncService` preserves Google Sheets schema v`1.0.0` (`15` tabs, `18` `Submission Tracker` headers) and protects `human_approved`, `approved_by`, `approved_at`, and `human_notes`.

## Backlink Verification & Monitoring Safeguards (Checkpoint 11)
* HTTP `200` alone never confirms publication; `PUBLISHED` requires supporting public-page evidence and stays strictly separate from `LINK_DETECTED` and `LINK_VERIFIED`. Actual observed `rel` tokens (`raw_rel_tokens_json`) remain independent of page indexability (`noindex`, canonical mismatch), and absent `rel` never proves PageRank or ranking gains.
* `robots.txt` restrictions, HTTP `401`/`403`, timeouts, DNS errors, `429`, `5xx`, truncated HTML, and JS-dependent SPA shells **never** mark a backlink broken or lost; prior verified status is preserved while transient retries use capped exponential backoff and truncated/JS-dependent pages route to `MANUAL_REVIEW_REQUIRED`.
* Monitoring runs explicitly on demand via `BacklinkMonitoringOrchestrator` (zero automatic background daemons), enforces `max_failures_before_lost >= 2`, preserves historical `LostBacklinkRecord` (`LST-...`) and `BacklinkVerification` (`VLG-...`) records cleanly across recovery (`resolved_at`), keeps `search-engine-submission` excluded from `Live Backlinks` and `Lost Backlinks`, and protects `Live Backlinks.notes` plus `Lost Backlinks.recovery_action` & `recovery_status` during v`1.0.0` Sheets sync.

## Dashboard, Reporting & Export Safeguards (Checkpoint 12)
* Dashboard queries, KPI aggregation, and all eight structured reports run strictly read-only (`read_only_session_scope`), scoped to `(tenant_id, website_id)`, and respect `ReportingAccessContext` permissions; optional `TenantIsolatedDashboardCache` keys include `(tenant_id, website_id, filter_signature, db_freshness_marker)` and never store credentials or share entries across tenants/websites.
* Reporting preserves exact lifecycle boundaries (`Opportunities` != `Submissions` != `PUBLISHED` != `LINK_DETECTED` != `LINK_VERIFIED`), excludes `search-engine-submission` (`INDEXING_ONLY`) from backlink counts/totals, preserves `DATA UNAVAILABLE` and `INSUFFICIENT` separately from genuine `0.0`, labels proxy evidence clearly, and never claims ranking, PageRank, or traffic gains.
* Exports redact tokens/secrets/emails (`scrub_sensitive_string`), neutralize CSV formula injection (`=`, `+`, `-`, `@` via `sanitize_csv_cell`), HTML-escape all dynamic strings against XSS in self-contained static HTML without external scripts/CDNs, and keep the Google Sheets `Dashboard` refresh (`DashboardTabSyncService`) strictly inside the unchanged 6-column v`1.0.0` layout (`15` tabs) while preserving live workbook formulas and human-protected columns.
