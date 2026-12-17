#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/profile-exchange.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_profile_exchange.py > "$dest/exchange.json"
cmp profile_exchange_checks.json "$dest/exchange.json"
cat "$dest/exchange.json"
./lean.sh ProfileExchange.lean > "$dest/ProfileExchange.log"
cat "$dest/ProfileExchange.log"
if grep -E 'warning|error\(|error:|[s]orryAx' "$dest/ProfileExchange.log"; then exit 1; fi
[ "$(grep -Ec "^'ProfileExchange\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/ProfileExchange.log")" -eq 8 ]
[ "$(grep -Ec "^'ProfileExchange\.expansion' depends on axioms: \[propext, Quot.sound\]$" "$dest/ProfileExchange.log")" -eq 1 ]
echo 'score and exchange checks passed'
