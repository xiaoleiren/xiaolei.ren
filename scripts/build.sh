#!/usr/bin/env bash
set -euo pipefail
export JEKYLL_ENV="${JEKYLL_ENV:-production}"
bundle exec jekyll build
python3 scripts/verify_built_site.py
