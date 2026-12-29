#!/bin/sh
# Fresh end-to-end check in a private directory.
set -eu
umask 077
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -R . "$work"
cd "$work"
check() {
    key=$1
    shift
    echo "Checking $key"
    if ! "$@" >"$key.new" 2>&1; then
       tail -10 "$key.new"|cut -c1-240
       exit 1
    fi
    if [ "$key" = grids ] || [ "$key" = refinement ]; then
        cmp "$key.new" "$key.log"
    else
        grep -E '^(src/Rows.antt: [0-9]+ declaration|checked:|native extensions|passed$|[0-9a-f]{64}  |sample searches passed)' "$key.log" >"$key.expected"
        grep -E '^(src/Rows.antt: [0-9]+ declaration|checked:|native extensions|passed$|[0-9a-f]{64}  |sample searches passed)' "$key.new" >"$key.actual"
        cmp "$key.actual" "$key.expected"
        cat "$key.actual"
    fi
}
check validation ./run.sh
check wide ./wide.sh
check unique ./unique.sh
check grid ./grid.sh
check grids python3 grids.py
check refine ./refine.sh
check refinement python3 refinement.py
echo "All seven checks passed"
