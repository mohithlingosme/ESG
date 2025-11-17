#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FRONTEND_DIR="$SCRIPT_DIR/../frontend/dashboard"

echo "==> Frontend build starting..."
cd "$FRONTEND_DIR"

if [[ "${SKIP_INSTALL:-}" != "1" ]]; then
  npm install
fi

npm run build
echo "Frontend build complete."
