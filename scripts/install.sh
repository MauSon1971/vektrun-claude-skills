#!/usr/bin/env bash
# Install script Vektrun Claude Skills
# Uso: curl -fsSL https://raw.githubusercontent.com/MauSon1971/vektrun-claude-skills/main/scripts/install.sh | bash
# O local: bash scripts/install.sh
set -euo pipefail

REPO_URL="https://github.com/MauSon1971/vektrun-claude-skills"
CLONE_DIR="${VEKTRUN_SKILLS_DIR:-$HOME/vektrun-claude-skills}"
CLAUDE_SKILLS_DIR="$HOME/.claude/skills"
INSTALL_MODE="${1:-symlink}"  # symlink | copy | selective

echo "[vektrun-install] Vektrun Claude Skills installer"
echo "[vektrun-install] Mode: $INSTALL_MODE"
echo ""

# 1. Verify requirements
command -v git >/dev/null 2>&1 || { echo "[install] ERROR: git required"; exit 1; }

# 2. Clone or update repo
if [ -d "$CLONE_DIR/.git" ]; then
    echo "[install] Repo exists · pulling latest..."
    cd "$CLONE_DIR" && git pull origin main
else
    echo "[install] Cloning to $CLONE_DIR..."
    git clone "$REPO_URL.git" "$CLONE_DIR"
fi

# 3. Ensure ~/.claude/skills exists
mkdir -p "$CLAUDE_SKILLS_DIR"

# 4. Install per mode
COUNT=0
for skill_dir in "$CLONE_DIR"/*/; do
    skill_name=$(basename "$skill_dir")
    # Skip non-skill dirs
    [ -f "$skill_dir/SKILL.md" ] || continue

    target="$CLAUDE_SKILLS_DIR/$skill_name"

    if [ -e "$target" ] || [ -L "$target" ]; then
        echo "[install]   ⚠️  $skill_name already exists · skipping"
        continue
    fi

    case "$INSTALL_MODE" in
        symlink)
            ln -sf "$skill_dir" "$target"
            ;;
        copy)
            cp -r "$skill_dir" "$target"
            ;;
        *)
            echo "[install] ERROR: unknown mode $INSTALL_MODE (use symlink|copy)"
            exit 1
            ;;
    esac
    echo "[install]   ✅ $skill_name"
    COUNT=$((COUNT + 1))
done

echo ""
echo "[vektrun-install] ✅ Installed $COUNT skills to $CLAUDE_SKILLS_DIR"
echo ""
echo "Next steps:"
echo "  1. Restart Claude Code to detect new skills"
echo "  2. Try: 'crisol' or 'plan' or '/despachar' triggers"
echo "  3. See SKILL_INDEX.md for full inventory"
echo "  4. Update anytime: bash $CLONE_DIR/scripts/install.sh"
