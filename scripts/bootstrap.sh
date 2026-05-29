#!/usr/bin/env bash
set -euo pipefail

echo "Turath uses Python and Node.js only for the dependency-light MVP."
python --version
node --version
echo "Run scripts/verify.sh to validate the local MVP."
