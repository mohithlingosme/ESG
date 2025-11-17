#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

export SKIP_INSTALL="${SKIP_INSTALL:-}"

"$SCRIPT_DIR/build_backend.sh"
"$SCRIPT_DIR/build_frontend.sh"

echo "Full-stack build finished."
