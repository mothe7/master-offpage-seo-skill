"""Validate SKILL.md frontmatter, references, architecture boundaries, and adapter parity."""

from __future__ import annotations

import argparse
import importlib
import json
from pathlib import Path
import re
import sys
from typing import Any

_SCRIPT_PATH = Path(__file__).resolve()
SKILL_DIR = _SCRIPT_PATH.parent.parent
SKILL_MD = SKILL_DIR / "SKILL.md"
PROJECT_ROOT = _SCRIPT_PATH.parents[4] if len(_SCRIPT_PATH.parents) > 4 else SKILL_DIR.parent

DEV_ONLY_DIRS: frozenset[str] = frozenset({"tests"})
DEV_ONLY_FILES: frozenset[str] = frozenset({"tests/test_database_persistence.py"})

REQUIRED_DIRS = (
    ".agents/skills/master-offpage-seo/references",
    ".agents/skills/master-offpage-seo/scripts",
    "agents/orchestrator",
    "agents/onboarding",
    "agents/competitor",
    "agents/discovery",
    "agents/quality",
    "agents/content",
    "agents/submission",
    "agents/verification",
    "agents/monitoring",
    "agents/reporting",
    "modules/image_submission",
    "modules/blog_submission",
    "modules/search_engine_submission",
    "modules/guest_post",
    "modules/web_2_0",
    "modules/substack",
    "modules/bookmarking",
    "modules/classified",
    "modules/directory",
    "modules/secondary_social_media",
    "modules/business_listing",
    "modules/profile_creation",
    "modules/article_submission",
    "modules/press_release",
    "modules/scoring",
    "modules/verification",
    "integrations/auth",
    "integrations/search_providers",
    "integrations/ai_providers",
    "integrations/seo_providers",
    "integrations/web_fetcher",
    "integrations/google_sheets",
    "integrations/google_drive",
    "integrations/google_search_console",
    "config",
    "database",
    "database/models",
    "database/repositories",
    "database/importers",
    "database/migrations",
    "database/migrations/versions",
    "logs",
    "tests",
    "platform-adapters/antigravity",
    "platform-adapters/claude-code",
    "platform-adapters/codex",
    "platform-adapters/cursor",
    "docs",
)

EXPECTED_MIGRATION_FILES = (
    "0001_initial_schema.py",
    "0002_quality_evidence_items.py",
    "0003_quality_evaluations.py",
    "0004_discovery_runs_and_candidates.py",
    "0005_competitor_intelligence.py",
    "0006_content_preparation.py",
    "0007_submission_management.py",
    "0008_backlink_verification_and_monitoring.py",
)

REQUIRED_FILES = (
    "alembic.ini",
    "database/session.py",
    "database/backup.py",
    "database/models/__init__.py",
    "database/repositories/__init__.py",
    "database/importers/__init__.py",
    "database/migrations/env.py",
    "agents/orchestrator/cli.py",
    "agents/orchestrator/__main__.py",
    "agents/orchestrator/adapters.py",
    "tests/test_database_persistence.py",
    "platform-adapters/antigravity/README.md",
    "platform-adapters/claude-code/README.md",
    "platform-adapters/claude-code/CLAUDE.md.template",
    "platform-adapters/claude-code/install.ps1",
    "platform-adapters/claude-code/install.sh",
    "platform-adapters/codex/README.md",
    "platform-adapters/codex/AGENTS.md.template",
    "platform-adapters/cursor/README.md",
    "platform-adapters/cursor/master-offpage-seo.mdc.template",
) + tuple(f"database/migrations/versions/{m}" for m in EXPECTED_MIGRATION_FILES)

EXPECTED_CANONICAL_CATEGORIES = (
    "image-submission",
    "blog-submission",
    "search-engine-submission",
    "guest-post",
    "web-2.0",
    "substack",
    "bookmarking",
    "classified",
    "directory",
    "secondary-social-media",
    "business-listing",
    "profile-creation",
    "article-submission",
    "press-release",
)

CATEGORY_PACKAGES = (
    "image_submission",
    "blog_submission",
    "search_engine_submission",
    "guest_post",
    "web_2_0",
    "substack",
    "bookmarking",
    "classified",
    "directory",
    "secondary_social_media",
    "business_listing",
    "profile_creation",
    "article_submission",
    "press_release",
)

EXPECTED_WORKBOOK_TABS_COUNT = 15
EXPECTED_WORKBOOK_SCHEMA_VERSION = "1.0.0"
EXPECTED_ORM_MODEL_COUNT = 36
EXPECTED_DASHBOARD_COLUMNS_COUNT = 6

try:
    import yaml  # type: ignore[import-untyped]
except ImportError:
    yaml = None  # type: ignore[assignment]


def _narrow_frontmatter_fallback(yaml_block: str) -> dict[str, Any]:
    """
    Narrowly scoped stdlib fallback for `.agents/skills/master-offpage-seo/SKILL.md`
    frontmatter when PyYAML is unavailable (supports top-level `key: val`, folded `>-`/`>`
    blocks, and 1-level nested `metadata:` key/value pairs only).
    """
    result: dict[str, Any] = {}
    lines = yaml_block.splitlines()
    idx = 0
    while idx < len(lines):
        raw = lines[idx]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            idx += 1
            continue
        if raw.startswith((" ", "\t")) or ":" not in raw:
            raise ValueError(f"Unsupported indentation or line in SKILL.md frontmatter: {raw!r}")
        key, rest = raw.split(":", 1)
        key = key.strip()
        val = rest.strip()
        if val in (">-", ">"):
            idx += 1
            folded: list[str] = []
            while idx < len(lines) and (lines[idx].startswith(("  ", "\t")) or not lines[idx].strip()):
                if lines[idx].strip():
                    folded.append(lines[idx].strip())
                idx += 1
            result[key] = " ".join(folded)
            continue
        if val == "":
            idx += 1
            nested: dict[str, str] = {}
            while idx < len(lines) and (lines[idx].startswith(("  ", "\t")) or not lines[idx].strip()):
                sub = lines[idx].strip()
                idx += 1
                if not sub or sub.startswith("#"):
                    continue
                if ":" not in sub:
                    raise ValueError(f"Unsupported nested entry under {key!r}: {sub!r}")
                sk, sv = sub.split(":", 1)
                nested[sk.strip()] = sv.strip().strip("'\"")
            result[key] = nested
            continue
        result[key] = val.strip("'\"")
        idx += 1
    return result


def parse_frontmatter(markdown_text: str) -> dict[str, Any]:
    """Extract and parse YAML frontmatter using PyYAML when installed, or narrow fallback."""
    if not markdown_text.startswith("---"):
        raise ValueError("SKILL.md must begin with '---' YAML frontmatter delimiter.")
    parts = markdown_text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("SKILL.md missing closing '---' YAML frontmatter delimiter.")
    block = parts[1]
    if yaml is not None:
        data = yaml.safe_load(block)
    else:
        data = _narrow_frontmatter_fallback(block)
    if not isinstance(data, dict):
        raise ValueError("YAML frontmatter must parse to a mapping.")
    return data


def _check_skill_and_references(errors: list[str], text: str, skill_dir: Path) -> None:
    for required_token in ("RESEARCH", "CONTENT_PREP", "CREATION", "human_approved", "DATA UNAVAILABLE"):
        if required_token not in text:
            errors.append(f"SKILL.md missing required safeguard keyword: {required_token!r}")

    refs_dir = skill_dir / "references"
    for ref_name in ("operating-modes.md", "quality-and-safeguards.md", "categories-14.md"):
        ref_rel = f"references/{ref_name}"
        if ref_rel not in text:
            errors.append(f"SKILL.md missing link/reference to {ref_rel!r}")
        ref_path = refs_dir / ref_name
        if not ref_path.is_file():
            errors.append(f"Missing reference document: {ref_path}")
        elif not ref_path.read_text(encoding="utf-8").strip():
            errors.append(f"Reference document is empty: {ref_path}")

    modes_md = refs_dir / "operating-modes.md"
    if modes_md.is_file():
        modes_text = modes_md.read_text(encoding="utf-8")
        for token in ("RESEARCH", "CONTENT_PREP", "CREATION", "Opportunity Status", "Submission Status"):
            if token not in modes_text:
                errors.append(f"operating-modes.md missing required section/token: {token!r}")

    safeguards_md = refs_dir / "quality-and-safeguards.md"
    if safeguards_md.is_file():
        sg_text = safeguards_md.read_text(encoding="utf-8")
        for token in ("DATA UNAVAILABLE", "tenant_id", "website_id", "INDEXING_ONLY", "HumanApproval"):
            if token not in sg_text:
                errors.append(f"quality-and-safeguards.md missing required safeguard token: {token!r}")

    cats_md = refs_dir / "categories-14.md"
    if cats_md.is_file():
        cats_text = cats_md.read_text(encoding="utf-8")
        for cat in EXPECTED_CANONICAL_CATEGORIES:
            if f"`{cat}`" not in cats_text:
                errors.append(f"categories-14.md missing canonical category `{cat}`.")


def run_validation(
    *,
    check_mirrors: bool = False,
    strict_mirrors: bool = False,
    strict_deps: bool = False,
    standalone: bool = False,
    portable: bool = False,
) -> dict[str, Any]:
    """Execute full read-only, portable runtime, or standalone skill validation."""
    errors: list[str] = []
    warnings: list[str] = []
    mirror_report: dict[str, str] = {}

    if standalone and portable:
        errors.append("--standalone and --portable cannot be combined.")
        return {
            "ok": False,
            "mode": "invalid",
            "errors": errors,
            "warnings": warnings,
            "mirrors": mirror_report,
            "pyyaml_available": yaml is not None,
        }

    if standalone and (check_mirrors or strict_mirrors):
        errors.append("--check-mirrors / --strict-mirrors cannot be used with --standalone mode.")
        return {
            "ok": False,
            "mode": "standalone",
            "errors": errors,
            "warnings": warnings,
            "mirrors": mirror_report,
            "pyyaml_available": yaml is not None,
        }

    if yaml is None:
        msg = (
            "Optional dependency PyYAML is not installed in this Python interpreter; "
            "using narrowly scoped SKILL.md frontmatter fallback. Run inside repository .venv "
            "(Windows: .\\.venv\\Scripts\\python.exe | POSIX: ./.venv/bin/python)."
        )
        if strict_deps:
            errors.append(msg)
        else:
            warnings.append(msg)

    if not SKILL_MD.exists():
        errors.append(f"Missing SKILL.md at {SKILL_MD}")
        return {
            "ok": False,
            "mode": "standalone" if standalone else "full",
            "errors": errors,
            "warnings": warnings,
            "mirrors": mirror_report,
            "pyyaml_available": yaml is not None,
        }

    text = SKILL_MD.read_text(encoding="utf-8")
    try:
        fm = parse_frontmatter(text)
    except Exception as exc:
        errors.append(f"Invalid frontmatter: {exc}")
        fm = {}

    if fm:
        name = fm.get("name", "")
        description = fm.get("description", "")
        metadata = fm.get("metadata")
        if not isinstance(name, str) or not name:
            errors.append("Frontmatter 'name' must be a non-empty string.")
        else:
            if len(name) > 64:
                errors.append("Frontmatter 'name' exceeds 64 characters.")
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
                errors.append("Frontmatter 'name' must use lowercase a-z, 0-9, and hyphens only.")
            if name != SKILL_DIR.name:
                errors.append(f"Frontmatter 'name' ({name}) must match directory ({SKILL_DIR.name}).")

        if not isinstance(description, str) or not description.strip():
            errors.append("Frontmatter 'description' must be a non-empty string.")
        elif len(description) > 1024:
            errors.append("Frontmatter 'description' exceeds 1024 characters.")

        if metadata is not None and not isinstance(metadata, dict):
            errors.append("Frontmatter 'metadata' must be a mapping when provided.")
        elif isinstance(metadata, dict):
            for req_meta in ("author", "version"):
                if not str(metadata.get(req_meta, "")).strip():
                    errors.append(f"Frontmatter metadata missing required key: {req_meta!r}")

    _check_skill_and_references(errors, text, SKILL_DIR)

    if standalone:
        return {
            "ok": len(errors) == 0,
            "mode": "standalone",
            "errors": errors,
            "warnings": warnings,
            "mirrors": mirror_report,
            "pyyaml_available": yaml is not None,
        }

    for rel_dir in REQUIRED_DIRS:
        if portable and rel_dir in DEV_ONLY_DIRS:
            continue
        if not (PROJECT_ROOT / rel_dir).is_dir():
            errors.append(f"Missing required directory: {rel_dir}")

    for rel_file in REQUIRED_FILES:
        if portable and rel_file in DEV_ONLY_FILES:
            continue
        if not (PROJECT_ROOT / rel_file).is_file():
            errors.append(f"Missing required file: {rel_file}")

    for pkg in CATEGORY_PACKAGES:
        for mod_file in ("observer.py", "discovery.py", "content_rules.py", "submission.py"):
            if not (PROJECT_ROOT / "modules" / pkg / mod_file).is_file():
                errors.append(f"Missing category module component: modules/{pkg}/{mod_file}")

    if str(PROJECT_ROOT) not in sys.path:
        sys.path.insert(0, str(PROJECT_ROOT))

    try:
        config_settings = importlib.import_module("config.settings")
        sheets_schema = importlib.import_module("integrations.google_sheets.schema")
        db_models = importlib.import_module("database.models")

        if config_settings.BACKLINK_CATEGORIES != EXPECTED_CANONICAL_CATEGORIES:
            errors.append(f"Canonical BACKLINK_CATEGORIES drifted: {config_settings.BACKLINK_CATEGORIES!r}")
        if len(config_settings.STANDARD_WORKBOOK_TABS) != EXPECTED_WORKBOOK_TABS_COUNT:
            errors.append(
                f"Expected {EXPECTED_WORKBOOK_TABS_COUNT} workbook tabs, got {len(config_settings.STANDARD_WORKBOOK_TABS)}"
            )
        if tuple(t.name for t in sheets_schema.TAB_SCHEMAS) != config_settings.STANDARD_WORKBOOK_TABS:
            errors.append("TAB_SCHEMAS names do not match STANDARD_WORKBOOK_TABS.")
        if sheets_schema.WORKBOOK_SCHEMA_VERSION != EXPECTED_WORKBOOK_SCHEMA_VERSION:
            errors.append(
                f"WORKBOOK_SCHEMA_VERSION drifted: {sheets_schema.WORKBOOK_SCHEMA_VERSION!r} != {EXPECTED_WORKBOOK_SCHEMA_VERSION!r}"
            )
        dash_cols = len(sheets_schema.TAB_SCHEMA_MAP["Dashboard"].columns)
        if dash_cols != EXPECTED_DASHBOARD_COLUMNS_COUNT:
            errors.append(f"Dashboard column count drifted: {dash_cols} != {EXPECTED_DASHBOARD_COLUMNS_COUNT}")
        models_count = len(db_models.ALL_MODELS)
        if models_count != EXPECTED_ORM_MODEL_COUNT:
            errors.append(f"Expected {EXPECTED_ORM_MODEL_COUNT} ORM models, got {models_count}")
    except ImportError as exc:
        msg = (
            f"Runtime dependency missing ({exc}); cannot verify SQLAlchemy ORM models / config. "
            "Invoke with repository .venv Python."
        )
        errors.append(msg)
    except Exception as exc:
        errors.append(f"Failed read-only config/schema/model verification: {exc}")

    if check_mirrors or strict_mirrors:
        try:
            adapters_mod = importlib.import_module("agents.orchestrator.adapters")
            installed = adapters_mod.inspect_installed_mirrors(PROJECT_ROOT)
            for name, rep in installed.items():
                mirror_report[name] = rep.status
                if rep.status != "IN_SYNC":
                    msg = f"Adapter mirror '{name}' ({rep.destination_path}) is {rep.status}: {rep.message}"
                    if strict_mirrors:
                        errors.append(msg)
                    else:
                        warnings.append(msg)
        except Exception as exc:
            errors.append(f"Failed mirror parity inspection: {exc}")

    return {
        "ok": len(errors) == 0,
        "mode": "portable" if portable else "full",
        "errors": errors,
        "warnings": warnings,
        "mirrors": mirror_report,
        "pyyaml_available": yaml is not None,
    }


def validate_skill(*, standalone: bool = False, portable: bool = False) -> list[str]:
    """Validate skill structure and return a list of errors (empty if valid)."""
    return list(run_validation(standalone=standalone, portable=portable)["errors"])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate universal off-page SEO skill & parity.")
    parser.add_argument(
        "--standalone",
        action="store_true",
        help="Validate standalone skill package only without requiring full repository modules.",
    )
    parser.add_argument(
        "--portable",
        action="store_true",
        help="Validate installed portable runtime without requiring development tests/ directory.",
    )
    parser.add_argument("--check-mirrors", action="store_true", help="Inspect optional installed mirrors.")
    parser.add_argument("--strict-mirrors", action="store_true", help="Fail if installed mirrors differ.")
    parser.add_argument("--strict-deps", action="store_true", help="Fail if optional PyYAML is absent.")
    parser.add_argument("--json", action="store_true", help="Print JSON diagnostics.")
    args = parser.parse_args(argv)

    result = run_validation(
        check_mirrors=args.check_mirrors,
        strict_mirrors=args.strict_mirrors,
        strict_deps=args.strict_deps,
        standalone=args.standalone,
        portable=args.portable,
    )
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        for w in result["warnings"]:
            print(f"WARNING: {w}", file=sys.stderr)
        for err in result["errors"]:
            print(f"ERROR: {err}", file=sys.stderr)
        if result["ok"]:
            print("SKILL_VALIDATION_OK: master-offpage-seo frontmatter and structure verified.")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
