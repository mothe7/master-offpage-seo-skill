# The 14 Backlink Categories & Responsibility Boundaries

## Supported Categories
1. `image-submission`
2. `blog-submission`
3. `search-engine-submission` *(indexing/discovery activity only—never counted as a backlink)*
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

## Module Boundary Rule
* Each category module (`modules/<package>/observer.py`, `modules/<package>/discovery.py`, `modules/<package>/content_rules.py`, and `modules/<package>/submission.py`) owns **only**: declarative category context/discovery strategy, content rules, declarative submission capability/metadata/retry profiles (`SUBMISSION_PROFILE`), category eligibility pre-filters, raw category observations built from fetched evidence via base contracts, and category reporting hints.
* Category modules **never** execute duplicate scoring, emit independent hard-rejection decisions, bypass `CentralScoringEngine` / `DecisionRouter` / `SubmissionSafetyGate` / `SubmissionStateMachine`, create accounts, submit forms autonomously, mark links `PUBLISHED`, perform unauthorized outreach, or award points merely for tag/JSON-LD/phrase presence.
* Centralized specialist services (`agents/discovery/orchestrator.py`, `agents/submission/orchestrator.py`, `modules/scoring/`, `modules/verification/`) own **all**: discovery orchestration, SSRF-safe HTML extraction boundaries, Mode C safety-gate execution, 100-point scoring, hard-rejection enforcement, spam-risk classification, dofollow eligibility prediction, and Checkpoint 11 live HTML backlink verification.
* Static DOM `rel` attributes observed on sample pages (`ObservedRelClassification`) remain strictly separate from predicted eligibility (`PredictedLinkAttribute`) and unverified live status (`ActualLinkAttribute.NOT_VERIFIED`).
