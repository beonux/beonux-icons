#!/usr/bin/env bash
# The two figures of the README: how long a full build of every theme takes, and how large the release archive is.
# Each has a limit, so that neither grows unseen. The limit of the time is wide: a machine of GitHub is slower.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
most_seconds=120 most_bytes=3000000
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

SECONDS=0
make -s build OUT="$work/themes" > /dev/null
took=$SECONDS
make -s dist OUT="$work/themes" DIST="$work/icons.tar.gz"
size="$(wc -c < "$work/icons.tar.gz")"

echo "  full build, every theme: ${took} s, may take ${most_seconds} s"
echo "  release archive: $((size)) bytes, may take ${most_bytes} bytes"
[ "$took" -le "$most_seconds" ] && [ "$size" -le "$most_bytes" ]
