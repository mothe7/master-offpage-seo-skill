#!/usr/bin/env bash
# Safely check parity or install the canonical universal skill for Claude Code on POSIX systems.
# Defaults strictly to dry-run check mode, requires --dest, and never silently overwrites.
set -euo pipefail

DEST=""
APPLY_FLAG=""
FORCE_FLAG=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dest)
      if [[ $# -lt 2 || -z "${2:-}" ]]; then
        echo "ERROR: --dest requires an explicit destination path." >&2
        exit 2
      fi
      DEST="$2"
      shift 2
      ;;
    --apply)
      APPLY_FLAG="--apply"
      shift
      ;;
    --force)
      FORCE_FLAG="--force"
      shift
      ;;
    *)
      echo "Unknown option: $1" >&2
      echo "Usage: $0 --dest <explicit-destination> [--apply] [--force]" >&2
      exit 2
      ;;
  esac
done

if [[ -z "$DEST" ]]; then
  echo "ERROR: Explicit --dest path is required (e.g., ./.claude/skills/master-offpage-seo)." >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
if [[ -x "$REPO_ROOT/.venv/bin/python" ]]; then
  PYTHON_EXE="$REPO_ROOT/.venv/bin/python"
elif [[ -x "$REPO_ROOT/.venv/Scripts/python.exe" ]]; then
  PYTHON_EXE="$REPO_ROOT/.venv/Scripts/python.exe"
elif command -v python3 >/dev/null 2>&1; then
  PYTHON_EXE="python3"
else
  PYTHON_EXE="python"
fi

CMD=("$PYTHON_EXE" "-m" "agents.orchestrator" "adapter-sync" "--target" "claude-skill" "--dest" "$DEST")
[[ -n "$APPLY_FLAG" ]] && CMD+=("$APPLY_FLAG")
[[ -n "$FORCE_FLAG" ]] && CMD+=("$FORCE_FLAG")

PYTHONPATH="$REPO_ROOT${PYTHONPATH:+:$PYTHONPATH}" exec "${CMD[@]}"
