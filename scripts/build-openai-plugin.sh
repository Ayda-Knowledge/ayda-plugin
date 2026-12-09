#!/usr/bin/env bash
# Build the OpenAI plugin-template ZIP from openai/ and the shared skills.
# scripts/check-openai-plugin.py checks the staged package before it is zipped.
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
version=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$root/openai/plugin.json")
out="$root/dist/ayda-openai-$version.zip"
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT

cp "$root/openai/plugin.json" "$root/openai/mcp.json" "$stage/"
cp -R "$root/openai/assets" "$stage/assets"
mkdir "$stage/skills"
for skill in "$root"/plugin/skills/*/; do
  name=$(basename "$skill")
  mkdir "$stage/skills/$name"
  cp "$skill/SKILL.md" "$stage/skills/$name/"
done

python3 "$root/scripts/check-openai-plugin.py" "$stage"

mkdir -p "$root/dist"
rm -f "$out"
(cd "$stage" && zip -qr "$out" .)
echo "$out"
