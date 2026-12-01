#!/usr/bin/env bash
# Run launcher --name checks. The log records the git SHA of this tree.
set -u
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
REPO_ROOT=$(cd "$SCRIPT_DIR/../.." && pwd)
LAUNCHER="$SCRIPT_DIR/run-molecule-vm.sh"
SHA=$(git -C "$REPO_ROOT" rev-parse HEAD)

run_case() {
    title=$1
    shift
    echo "----- ${title} -----"
    set +e
    "$LAUNCHER" "$@" 2>&1
    rc=$?
    set -e
    echo "exit=${rc}"
    echo
}

echo "===== name-check $(date -u +%Y-%m-%dT%H:%M:%SZ) ====="
echo "git_sha=${SHA}"
echo
run_case "stop --name (no value)" stop --name
run_case "stop --name .." stop --name ..
run_case "stop --name a/b" stop --name a/b
run_case "stop --name ." stop --name .
run_case "stop --name -foo" stop --name -foo
run_case "stop --name ubuntu-2404 (valid, already stopped)" stop --name ubuntu-2404
