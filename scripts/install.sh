#!/usr/bin/env bash
# Eco Protocol Installer — Suite Master Skills (Linux / macOS)

SKILL="${1:-all}"
PLATFORM="${2:-antigravity}"
REPO_BASE="https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main"

MASTER_SKILLS=(
    "eco"
    "a-agente" "a-atendimento" "a-browser" "a-coach-montanha" "a-conteudo"
    "a-desktop" "a-gsd" "a-healing" "a-impeccable" "a-infra"
    "a-legal" "a-obsidian" "a-procedimento" "a-reversa" "a-seguranca"
    "a-tutor" "a-understand" "a-video"
)

echo -e "\033[0;32m🌿 Eco Protocol Installer — Suite Master Skills\033[0m"

if [ "$PLATFORM" == "claude" ]; then
    BASE_DIR="$HOME/.claude/skills"
elif [ "$PLATFORM" == "cursor" ]; then
    BASE_DIR="$(pwd)/.cursor/skills"
elif [ "$PLATFORM" == "agents" ]; then
    BASE_DIR="$(pwd)/.agents/skills"
else
    BASE_DIR="$HOME/.gemini/config/skills"
fi

mkdir -p "$BASE_DIR"

if [ "$SKILL" == "all" ]; then
    echo -e "\033[0;36m📦 Instalando todas as 18 Master Skills em: $BASE_DIR\033[0m"
    SKILLS_TO_INSTALL=("${MASTER_SKILLS[@]}")
else
    echo -e "\033[0;36m🎯 Instalando Master Skill individual [$SKILL] em: $BASE_DIR\033[0m"
    SKILLS_TO_INSTALL=("$SKILL")
fi

for s in "${SKILLS_TO_INSTALL[@]}"; do
    TARGET_FOLDER="$BASE_DIR/$s"
    mkdir -p "$TARGET_FOLDER"
    
    curl -fsSL "$REPO_BASE/skills/$s/SKILL.md" -o "$TARGET_FOLDER/SKILL.md"
    curl -fsSL "$REPO_BASE/skills/$s/README.md" -o "$TARGET_FOLDER/README.md" 2>/dev/null || true
    echo -e "  \033[0;32m✅ [$s] instalada com sucesso.\033[0m"
done

# Instalar diretiva global de eficiência AGENTS.md
RULES_DIR="$HOME/.gemini/config/plugins/efficiency-toolkit/rules"
mkdir -p "$RULES_DIR"
curl -fsSL "$REPO_BASE/rules/AGENTS.md" -o "$RULES_DIR/AGENTS.md" 2>/dev/null || true

echo ""
echo -e "\033[0;36m🎉 Instalação concluída com sucesso!\033[0m"
echo -e "\033[0;33m🚀 Suas Master Skills já estão ativas com o motor de ultra-eficiência @eco.\033[0m"
