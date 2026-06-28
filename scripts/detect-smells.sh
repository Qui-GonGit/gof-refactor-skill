#!/usr/bin/env bash
# detect-smells.sh — heuristic code-smell scanner (Phase 1 of the GoF Refactor skill)
#
# Output: "<file>:<line>  SMELL  hint"  — one smell per line, grep/sort friendly.
#
# This is intentionally a heuristic. Always confirm findings with a manual read.
# It only points at suspects; it cannot decide whether a smell is real.

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "usage: $0 <file-or-dir> [file-or-dir ...]" >&2
  exit 2
fi

files=()
for arg in "$@"; do
  if [[ -f "$arg" ]]; then
    files+=("$arg")
  elif [[ -d "$arg" ]]; then
    while IFS= read -r f; do
      files+=("$f")
    done < <(find "$arg" -type f \
      \( -name '*.py' -o -name '*.js' -o -name '*.ts' -o -name '*.tsx' -o -name '*.jsx' \
         -o -name '*.java' -o -name '*.kt' -o -name '*.cs' -o -name '*.php' -o -name '*.go' \) \
      -not -path '*/node_modules/*' -not -path '*/.git/*' -not -path '*/vendor/*' \
      -not -path '*/dist/*' -not -path '*/build/*' -not -path '*/target/*')
  else
    echo "warning: not found, skipping: $arg" >&2
  fi
done

if [[ ${#files[@]} -eq 0 ]]; then
  echo "no source files found in given paths" >&2
  exit 0
fi

# Deduplicate while preserving order.
mapfile -t files < <(printf '%s\n' "${files[@]}" | awk '!seen[$0]++')

report() { printf '%s:%s  %s  %s\n' "$1" "$2" "$3" "$4"; }

god_class_method_count=${GOF_GOD_CLASS_METHODS:-25}

for f in "${files[@]}"; do
  [[ -f "$f" ]] || continue

  # God class proxy: too many method-like lines in one file.
  methods=$(grep -En '^[[:space:]]*(def |public |private |protected |static |void |function |func )' "$f" 2>/dev/null | wc -l || echo 0)
  if [[ "$methods" -gt "$god_class_method_count" ]]; then
    report "$f" 1 "GOD-CLASS-PROXY" "file has ${methods} method-like lines (threshold ${god_class_method_count}) — consider Facade/Extract Class"
  fi

  # Large file: soft signal of god class.
  lines=$(wc -l < "$f" | tr -d ' ')
  if [[ "$lines" -gt 400 ]]; then
    report "$f" 1 "LARGE-FILE" "file is ${lines} lines — review for god class / extract class"
  fi

  # switch / if-else chain (heuristic for type dispatch).
  if grep -Enq '^[[:space:]]*(switch|case |if .*==|elif |else if )' "$f"; then
    grep -En '^[[:space:]]*(switch|case |if .*==|elif |else if )' "$f" 2>/dev/null | head -n 20 | while IFS=: read -r ln _; do
      report "$f" "$ln" "BRANCH-CHAIN" "switch/if-else chain — consider Strategy/State"
    done
  fi

  # instanceof / isinstance type checks.
  if grep -Enq 'instanceof |isinstance\(' "$f"; then
    grep -En 'instanceof |isinstance\(' "$f" 2>/dev/null | head -n 20 | while IFS=: read -r ln _; do
      report "$f" "$ln" "TYPE-CHECK" "instanceof/isinstance — consider Strategy/Visitor"
    done
  fi

  # Singleton suspicion (often overused).
  if grep -Enqi '(private[[:space:]]+static[[:space:]]+.*[Ii]nstance|getInstance|@Singleton|__instance)' "$f"; then
    grep -Enq '(private[[:space:]]+static[[:space:]]+.*[Ii]nstance|getInstance|@Singleton|__instance)' "$f" | head -n 5 | while IFS=: read -r ln _; do
      report "$f" "$ln" "SINGLETON" "singleton-like construct — verify genuinely needed"
    done
  fi

  # Long-parameter list: function with 7+ params.
  grep -En '\(([^,]*,){6,}' "$f" 2>/dev/null | head -n 10 | while IFS=: read -r ln _; do
    report "$f" "$ln" "LONG-PARAMS" "function with 7+ params — consider Builder / Parameter Object"
  done

  # Very long line.
  awk -v f="$f" 'length($0) > 200 { printf "%s:%d  VERY-LONG-LINE  >200 chars\n", f, NR }' "$f" || true
done