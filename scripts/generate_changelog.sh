#!/bin/bash
# generate_changelog.sh - Gera changelog a partir de commits convencionais
#
# Uso:
#   ./generate_changelog.sh                    # Gera desde a ultima tag
#   ./generate_changelog.sh v1.0.0..v1.1.0     # Range especifico
#   ./generate_changelog.sh --all              # Todos os commits
#   ./generate_changelog.sh --unreleased       # Apenas commits sem tag

set -e

# Cores
BLUE='\033[0;34m'
GREEN='\033[0;32m'
NC='\033[0m'

# Configuracao
OUTPUT_FILE="CHANGELOG.md"
TEMP_FILE=$(mktemp)

# Parse argumentos
RANGE=""
MODE="since-last-tag"

while [[ $# -gt 0 ]]; do
    case $1 in
        --all)
            MODE="all"
            shift
            ;;
        --unreleased)
            MODE="unreleased"
            shift
            ;;
        *)
            RANGE="$1"
            MODE="range"
            shift
            ;;
    esac
done

# Determinar range de commits
get_commit_range() {
    case $MODE in
        all)
            echo ""
            ;;
        unreleased)
            local last_tag=$(git describe --tags --abbrev=0 2>/dev/null || echo "")
            if [[ -n "$last_tag" ]]; then
                echo "${last_tag}..HEAD"
            else
                echo ""
            fi
            ;;
        range)
            echo "$RANGE"
            ;;
        since-last-tag)
            local last_tag=$(git describe --tags --abbrev=0 2>/dev/null || echo "")
            if [[ -n "$last_tag" ]]; then
                echo "${last_tag}..HEAD"
            else
                echo ""
            fi
            ;;
    esac
}

# Categorizar commits
categorize_commits() {
    local range="$1"
    local format="%s|%h|%an"

    # Arrays para categorias
    declare -a features=()
    declare -a fixes=()
    declare -a refactors=()
    declare -a docs=()
    declare -a tests=()
    declare -a chores=()
    declare -a others=()

    while IFS='|' read -r message hash author; do
        # Extrair tipo do commit convencional
        if [[ "$message" =~ ^feat(\(.+\))?:\ (.+) ]]; then
            features+=("- ${BASH_REMATCH[2]} (\`$hash\`)")
        elif [[ "$message" =~ ^fix(\(.+\))?:\ (.+) ]]; then
            fixes+=("- ${BASH_REMATCH[2]} (\`$hash\`)")
        elif [[ "$message" =~ ^refactor(\(.+\))?:\ (.+) ]]; then
            refactors+=("- ${BASH_REMATCH[2]} (\`$hash\`)")
        elif [[ "$message" =~ ^docs(\(.+\))?:\ (.+) ]]; then
            docs+=("- ${BASH_REMATCH[2]} (\`$hash\`)")
        elif [[ "$message" =~ ^test(\(.+\))?:\ (.+) ]]; then
            tests+=("- ${BASH_REMATCH[2]} (\`$hash\`)")
        elif [[ "$message" =~ ^chore(\(.+\))?:\ (.+) ]]; then
            chores+=("- ${BASH_REMATCH[2]} (\`$hash\`)")
        else
            others+=("- $message (\`$hash\`)")
        fi
    done < <(git log $range --pretty=format:"$format" --no-merges 2>/dev/null)

    # Escrever no arquivo temporario
    {
        echo "# Changelog"
        echo ""
        echo "## [Unreleased] - $(date +%Y-%m-%d)"
        echo ""

        if [[ ${#features[@]} -gt 0 ]]; then
            echo "### ✨ Features"
            printf '%s\n' "${features[@]}"
            echo ""
        fi

        if [[ ${#fixes[@]} -gt 0 ]]; then
            echo "### 🐛 Bug Fixes"
            printf '%s\n' "${fixes[@]}"
            echo ""
        fi

        if [[ ${#refactors[@]} -gt 0 ]]; then
            echo "### ♻️ Refactoring"
            printf '%s\n' "${refactors[@]}"
            echo ""
        fi

        if [[ ${#docs[@]} -gt 0 ]]; then
            echo "### 📚 Documentation"
            printf '%s\n' "${docs[@]}"
            echo ""
        fi

        if [[ ${#tests[@]} -gt 0 ]]; then
            echo "### 🧪 Tests"
            printf '%s\n' "${tests[@]}"
            echo ""
        fi

        if [[ ${#chores[@]} -gt 0 ]]; then
            echo "### 🔧 Maintenance"
            printf '%s\n' "${chores[@]}"
            echo ""
        fi

        if [[ ${#others[@]} -gt 0 ]]; then
            echo "### 📝 Other Changes"
            printf '%s\n' "${others[@]}"
            echo ""
        fi

    } > "$TEMP_FILE"
}

# Main
main() {
    echo -e "${BLUE}[INFO]${NC} Generating changelog..."

    # Verificar se eh um repositorio git
    if ! git rev-parse --git-dir > /dev/null 2>&1; then
        echo "Error: Not a git repository"
        exit 1
    fi

    local range=$(get_commit_range)
    echo -e "${BLUE}[INFO]${NC} Commit range: ${range:-all commits}"

    categorize_commits "$range"

    # Verificar se existente
    if [[ -f "$OUTPUT_FILE" ]]; then
        # Manter versoes anteriores, apenas atualizar Unreleased
        # Encontrar onde comeca a proxima versao
        local unreleased_end=$(grep -n "^## \[" "$OUTPUT_FILE" | grep -v "Unreleased" | head -1 | cut -d: -f1)

        if [[ -n "$unreleased_end" ]]; then
            # Manter historico existente
            tail -n +$unreleased_end "$OUTPUT_FILE" >> "$TEMP_FILE"
        fi
    fi

    mv "$TEMP_FILE" "$OUTPUT_FILE"

    echo -e "${GREEN}[OK]${NC} Changelog updated: $OUTPUT_FILE"

    # Mostrar resumo
    echo ""
    echo "Summary:"
    grep -E "^###" "$OUTPUT_FILE" | head -10 || true
}

main
