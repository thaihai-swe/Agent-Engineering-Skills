#!/usr/bin/env bash
# Summarize a repository's non-generated workspace for COMPONENTS.md authoring.
# Usage: bash scripts/map-workspace.sh [repository-root]

set -euo pipefail

repository_root="${1:-.}"

if [[ ! -d "$repository_root" ]]; then
  echo "ERROR: repository root is not a directory: $repository_root" >&2
  exit 1
fi

cd "$repository_root"

is_excluded() {
  case "$1" in
    ./.git*|./node_modules*|./vendor*|./dist*|./build*|./coverage*|./.next*|./.nuxt*|./target*|./out*|./.cache*|./.turbo*|./.venv*|./venv*)
      return 0
      ;;
    *)
      return 1
      ;;
  esac
}

printf 'DIRECTORY\tFILES\tLINES\tDOMINANT_TYPES\n'

while IFS= read -r directory; do
  [[ "$directory" == "." ]] && continue
  is_excluded "$directory" && continue

  files=()
  while IFS= read -r -d '' file; do
    relative_file="./${file#./}"
    is_excluded "$relative_file" && continue
    files+=("$file")
  done < <(find "$directory" -type f -print0)

  file_count=${#files[@]}
  (( file_count == 0 )) && continue

  line_count=0
  declare -A extension_counts=()
  for file in "${files[@]}"; do
    lines=$(wc -l < "$file" | tr -d '[:space:]')
    line_count=$((line_count + lines))

    filename=${file##*/}
    if [[ "$filename" == *.* && "$filename" != .* ]]; then
      extension=".${filename##*.}"
    else
      extension="[no extension]"
    fi
    extension_counts["$extension"]=$(( ${extension_counts["$extension"]:-0} + 1 ))
  done

  dominant_types=$(for extension in "${!extension_counts[@]}"; do
    printf '%s\t%s\n' "${extension_counts[$extension]}" "$extension"
  done | sort -rn -k1,1 -k2,2 | head -3 | awk '{print $2}' | paste -sd ', ' -)

  printf '%s\t%s\t%s\t%s\n' "${directory#./}/" "$file_count" "$line_count" "$dominant_types"
done < <(find . -type d -print | sort)
