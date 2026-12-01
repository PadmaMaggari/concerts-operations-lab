#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
output_dir="${repo_root}/build"
output_bar="${output_dir}/OrderIntegrationApp.bar"

if ! command -v ibmint >/dev/null 2>&1; then
  printf 'Error: ibmint was not found. Run this script from an ACE 13 installation environment.\n' >&2
  exit 127
fi

mkdir -p "${output_dir}"
ibmint package \
  --input-path "${repo_root}" \
  --project OrderIntegrationApp \
  --output-bar-file "${output_bar}"

printf 'Created %s\n' "${output_bar}"
