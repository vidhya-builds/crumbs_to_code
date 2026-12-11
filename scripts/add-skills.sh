#!/usr/bin/env bash
# Copy the hub's Claude skills into another project.
#
#   scripts/add-skills.sh <project-dir> [skill ...]
#
# Skills: impeccable, taste, brag-slim, brag (full, ~17 MB with music).
# With no skill names it copies impeccable, taste and brag-slim.
# Each skill lands in <project-dir>/.claude/skills/<name>/ together with
# its upstream LICENSE (and NOTICE/credits where the upstream has them).
# Hooks are not installed; see skills/README.md.
set -euo pipefail

hub="$(cd "$(dirname "$0")/.." && pwd)"
vendor="$hub/skills/vendor"

if [ $# -lt 1 ]; then
  sed -n '2,11p' "$0" | sed 's/^# \{0,1\}//'
  exit 1
fi
target="$1"; shift
[ -d "$target" ] || { echo "No such folder: $target" >&2; exit 1; }
skills=("$@")
[ ${#skills[@]} -gt 0 ] || skills=(impeccable taste brag-slim)

# Make sure the pinned skill sources are checked out.
git -C "$hub" submodule update --init --depth 1 skills/vendor >/dev/null

copy() { # <name> <source dir> <repo dir> [extra files...]
  local name="$1" src="$2" repo="$3"; shift 3
  local dest="$target/.claude/skills/$name"
  if [ -e "$dest" ]; then
    echo "skip  $name (already in $dest; delete it first to update)"
    return
  fi
  mkdir -p "$dest"
  cp -R "$src/." "$dest/"
  cp "$repo/LICENSE" "$dest/LICENSE"
  for extra in "$@"; do cp "$repo/$extra" "$dest/"; done
  printf 'Copied from %s at commit %s via the Crumbs to Code hub.\n' \
    "$(git -C "$repo" remote get-url origin)" "$(git -C "$repo" rev-parse HEAD)" > "$dest/SOURCE.txt"
  echo "added $name -> $dest"
}

for s in "${skills[@]}"; do
  case "$s" in
    impeccable) copy impeccable "$vendor/impeccable/plugin/skills/impeccable" "$vendor/impeccable" NOTICE.md ;;
    taste)      copy design-taste-frontend "$vendor/taste-skill/skills/taste-skill" "$vendor/taste-skill" ;;
    brag-slim)  copy brag-slim "$vendor/brag/skills/brag-slim" "$vendor/brag" ;;
    brag)       copy brag "$vendor/brag/skills/brag" "$vendor/brag" ;;
    *) echo "Unknown skill: $s (use impeccable, taste, brag-slim or brag)" >&2; exit 1 ;;
  esac
done

case " ${skills[*]} " in *" brag "*)
  echo
  echo "Note: /brag bundles music by Sascha Ende (CC BY 4.0). Any video that uses it must credit:"
  echo '  "Music: Sascha Ende, ende.app (CC BY 4.0)"' ;;
esac
