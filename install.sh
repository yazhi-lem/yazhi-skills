#!/usr/bin/env bash
# Install yazhi-skills into any tool that reads a flat directory of
# <skill-name>/SKILL.md — Claude Code, Claude Desktop, Pi, or your own agent.
#
# Claude Code users can instead install this repo as a plugin:
#   /plugin marketplace add yazhi-lem/yazhi-skills
#   /plugin install yazhi-skills@yazhi-skills
#
# Pi users: ./install.sh --pi installs into ~/.pi/agent/skills, which Pi
# discovers at startup. Invoke a skill explicitly with /skill:<name>.
# See README.md and docs/pi.md. This script exists for everything that isn't
# a plugin host.

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$REPO_ROOT/skills"

DEST="${HOME}/.claude/skills"
MODE="symlink"
CATEGORIES=()
PROFILE=""
FORCE=0
DRY_RUN=0
PI_AGENTS=0

usage() {
  cat <<'EOF'
Usage: ./install.sh [options]

Options:
  -d, --dest DIR       Install into DIR (default: ~/.claude/skills)
  -p, --project        Shorthand for --dest ./.claude/skills
      --pi             Install into ~/.pi/agent/skills (Pi user skills)
      --pi-project     Install into ./.pi/skills (Pi project skills)
      --agents         Install into ~/.agents/skills (Agent Skills spec)
      --pi-agents      Install the Pi subagent roster (agents/*.md) into
                       ~/.pi/agent/agents. Requires the subagent extension.
  -c, --category NAME  Install only this category (repeatable).
                       One of: agentic ai-ml computer-use design fde gtm indic
                               git security social-media sovereign tamil tools yazh-life
                               startup yazhi-code yazhi-org yazhi-purpose yazhi-growth
      --profile NAME   Install a named profile (requires Python 3.8+).
                       Cannot be combined with --category or --pi-agents.
  -m, --mode MODE      symlink (default) or copy
  -f, --force          Overwrite existing entries with the same name
  -n, --dry-run        Print what would happen, change nothing
  -l, --list           List available profiles and skills and exit
  -h, --help           Show this help

Examples:
  ./install.sh                              # all skills, symlinked into ~/.claude/skills
  ./install.sh --pi                         # all skills, into ~/.pi/agent/skills
  ./install.sh --pi-project                 # into this repo's .pi/skills
  ./install.sh -c yazh-life -c tamil        # just those two categories
  ./install.sh --profile portable           # skip Yazhi-specific categories
  ./install.sh --project --mode copy        # vendor into this repo's .claude/skills
  ./install.sh --dest ~/my-agent/skills -m copy
  ./install.sh --pi-agents                  # Yazhi roster -> ~/.pi/agent/agents
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    -d|--dest)     DEST="$2"; shift 2 ;;
    -p|--project)  DEST="$PWD/.claude/skills"; shift ;;
    --pi)          DEST="${HOME}/.pi/agent/skills"; shift ;;
    --pi-project)  DEST="$PWD/.pi/skills"; shift ;;
    --agents)      DEST="${HOME}/.agents/skills"; shift ;;
    --pi-agents)   PI_AGENTS=1; shift ;;
    -c|--category) CATEGORIES+=("$2"); shift 2 ;;
    --profile)
      if [ -n "$PROFILE" ] || [ -z "${2:-}" ]; then
        echo "--profile requires a single profile name" >&2
        exit 2
      fi
      PROFILE="$2"; shift 2 ;;
    -m|--mode)     MODE="$2"; shift 2 ;;
    -f|--force)    FORCE=1; shift ;;
    -n|--dry-run)  DRY_RUN=1; shift ;;
    -l|--list)
      if command -v python3 >/dev/null; then
        echo "Profiles:"
        python3 -B "$REPO_ROOT/scripts/profiles.py"
        echo "Skills:"
      else
        echo "Python 3 is required to list profiles" >&2
      fi
      for f in "$SRC"/*/*/SKILL.md; do
        d="$(dirname "$f")"
        printf '%-14s %s\n' "$(basename "$(dirname "$d")")" "$(basename "$d")"
      done
      exit 0 ;;
    -h|--help)     usage; exit 0 ;;
    *) echo "unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done

case "$MODE" in
  symlink|copy) ;;
  *) echo "--mode must be 'symlink' or 'copy', got '$MODE'" >&2; exit 2 ;;
esac

if [ -n "$PROFILE" ]; then
  if [ "${#CATEGORIES[@]}" -gt 0 ] || [ "$PI_AGENTS" -eq 1 ]; then
    echo "--profile cannot be combined with --category or --pi-agents" >&2
    exit 2
  fi
  selected="$(python3 -B "$REPO_ROOT/scripts/profiles.py" "$PROFILE")" || exit 2
  while IFS= read -r cat; do
    [ -z "$cat" ] || CATEGORIES+=("$cat")
  done <<< "$selected"
fi

if [ "$PI_AGENTS" -eq 1 ]; then
  SRC="$REPO_ROOT/agents"
  DEST="${HOME}/.pi/agent/agents"
  [ -d "$SRC" ] || { echo "no agents directory at $SRC" >&2; exit 2; }
  [ "$DRY_RUN" -eq 1 ] || mkdir -p "$DEST"
  installed=0
  skipped=0
  for f in "$SRC"/*.md; do
    name="$(basename "$f")"
    [ "$name" = "README.md" ] && continue
    target="$DEST/$name"
    if [ -e "$target" ] || [ -L "$target" ]; then
      if [ "$FORCE" -eq 1 ]; then
        [ "$DRY_RUN" -eq 1 ] || rm -f "$target"
      else
        echo "skip   $name (already exists; use --force to replace)"
        skipped=$((skipped + 1))
        continue
      fi
    fi
    if [ "$DRY_RUN" -eq 1 ]; then
      echo "would $MODE $name -> $target"
    elif [ "$MODE" = "symlink" ]; then
      ln -s "$f" "$target"
    else
      cp "$f" "$target"
    fi
    installed=$((installed + 1))
  done
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "dry run: $installed agent(s) would be installed into $DEST"
  else
    echo "installed $installed agent(s) into $DEST ($MODE), skipped $skipped"
    echo "Pi: restart pi or run /reload; the agents are callable via the subagent tool."
  fi
  exit 0
fi

if [ -z "$PROFILE" ] && [ "${#CATEGORIES[@]}" -eq 0 ]; then
  for d in "$SRC"/*/; do CATEGORIES+=("$(basename "$d")"); done
fi

for cat in "${CATEGORIES[@]}"; do
  if [ ! -d "$SRC/$cat" ]; then
    echo "no such category: $cat (see ./install.sh --list)" >&2
    exit 2
  fi
done

[ "$DRY_RUN" -eq 1 ] || mkdir -p "$DEST"

installed=0
skipped=0

for cat in "${CATEGORIES[@]}"; do
  for skill_dir in "$SRC/$cat"/*/; do
    [ -f "$skill_dir/SKILL.md" ] || continue
    name="$(basename "$skill_dir")"
    target="$DEST/$name"

    if [ -e "$target" ] || [ -L "$target" ]; then
      if [ "$FORCE" -eq 1 ]; then
        [ "$DRY_RUN" -eq 1 ] || rm -rf "$target"
      else
        echo "skip   $name (already exists; use --force to replace)"
        skipped=$((skipped + 1))
        continue
      fi
    fi

    if [ "$DRY_RUN" -eq 1 ]; then
      echo "would $MODE $cat/$name -> $target"
    elif [ "$MODE" = "symlink" ]; then
      ln -s "${skill_dir%/}" "$target"
    else
      cp -R "${skill_dir%/}" "$target"
    fi
    installed=$((installed + 1))
  done
done

if [ "$DRY_RUN" -eq 1 ]; then
  echo "dry run: $installed skill(s) would be installed into $DEST"
else
  echo "installed $installed skill(s) into $DEST ($MODE), skipped $skipped"
  case "$DEST" in
    */.pi/*|*/.pi) echo "Pi: restart pi or run /reload to pick them up; invoke with /skill:<name>." ;;
    */.claude/*)   echo "Claude Code: restart or run /reload-plugins to pick them up." ;;
    *)             echo "restart your agent to pick them up." ;;
  esac
fi
