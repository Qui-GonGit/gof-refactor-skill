#!/usr/bin/env bash
# Run the end-to-end example: characterization tests must stay GREEN on the
# refactored code (Strategy + Parameter Object). Sanity check for the skill.
#
# Usage:  ./examples/discount-engine/run-demo.sh

set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
cd "$here"

echo "## Phase 1 — heuristic smell scan on the ORIGINAL legacy file"
echo "(guess: switch-on-type + long-params + god class)"
"$here/../../scripts/detect-smells.sh" legacy/discount.py.legacy-original || true
echo
echo "## Phase 6 — final test suite on the REFACTORED code (must be GREEN)"
PYTHONPATH=. python3 -m unittest discover -s tests -v 2>&1 | tail -25