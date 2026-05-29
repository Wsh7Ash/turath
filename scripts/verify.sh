#!/usr/bin/env bash
set -euo pipefail

python -m unittest discover -s tests -v
python -m py_compile services/catalog-api/turath_catalog/domain.py services/catalog-api/turath_catalog/server.py
node --check apps/workbench/app.js
