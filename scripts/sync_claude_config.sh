#!/bin/bash
# sync_claude_config.sh - Sincroniza configuracoes ~/.claude/ com o projeto
#
# Uso:
#   ./sync_claude_config.sh              # Sync bidirecional (mais recente vence)
#   ./sync_claude_config.sh --to-home    # Projeto -> Home
#   ./sync_claude_config.sh --to-project # Home -> Projeto
#   ./sync_claude_config.sh --dry-run    # Mostrar o que seria feito

set -e

# Configuracao
HOME_CLAUDE="$HOME/.claude"
HOME_CURSOR="$HOME/.cursor"
PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PROJECT_CLAUDE="$PROJECT_DIR/.claude"
PROJECT_CURSOR="$PROJECT_DIR/.cursor"

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Funcoes
log_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
log_success() { echo -e "${GREEN}[OK]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# Parse argumentos
MODE="bidirectional"
DRY_RUN=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --to-home)
            MODE="to-home"
            shift
            ;;
        --to-project)
            MODE="to-project"
            shift
            ;;
        --dry-run)
            DRY_RUN=true
            shift
            ;;
        *)
            log_error "Argumento desconhecido: $1"
            exit 1
            ;;
    esac
done

# Verificar diretorios
check_dirs() {
    if [[ ! -d "$HOME_CLAUDE" ]]; then
        log_warn "Diretorio $HOME_CLAUDE nao existe. Criando..."
        mkdir -p "$HOME_CLAUDE"
    fi

    if [[ ! -d "$PROJECT_CLAUDE" ]]; then
        log_warn "Diretorio $PROJECT_CLAUDE nao existe. Criando..."
        mkdir -p "$PROJECT_CLAUDE"
    fi
}

# Sync uma pasta
sync_folder() {
    local src="$1"
    local dst="$2"
    local name="$3"

    if [[ ! -d "$src" ]]; then
        log_warn "Origem nao existe: $src"
        return
    fi

    log_info "Sincronizando $name: $src -> $dst"

    if [[ "$DRY_RUN" == true ]]; then
        rsync -avhn --delete "$src/" "$dst/"
    else
        rsync -av --delete "$src/" "$dst/"
        log_success "$name sincronizado"
    fi
}

# Sync bidirecional (mais recente vence)
sync_bidirectional() {
    local folder="$1"
    local home_path="$2/$folder"
    local project_path="$3/$folder"

    if [[ ! -d "$home_path" && ! -d "$project_path" ]]; then
        return
    fi

    # Se um nao existe, copiar do outro
    if [[ ! -d "$home_path" ]]; then
        log_info "Criando $home_path a partir do projeto"
        if [[ "$DRY_RUN" == false ]]; then
            cp -r "$project_path" "$home_path"
        fi
        return
    fi

    if [[ ! -d "$project_path" ]]; then
        log_info "Criando $project_path a partir do home"
        if [[ "$DRY_RUN" == false ]]; then
            cp -r "$home_path" "$project_path"
        fi
        return
    fi

    # Ambos existem - verificar qual eh mais recente
    local home_time=$(find "$home_path" -type f -printf '%T@\n' 2>/dev/null | sort -n | tail -1)
    local project_time=$(find "$project_path" -type f -printf '%T@\n' 2>/dev/null | sort -n | tail -1)

    # Default para 0 se vazio
    home_time=${home_time:-0}
    project_time=${project_time:-0}

    if (( $(echo "$home_time > $project_time" | bc -l) )); then
        log_info "$folder: Home mais recente -> copiando para projeto"
        if [[ "$DRY_RUN" == false ]]; then
            rsync -av --delete "$home_path/" "$project_path/"
        fi
    elif (( $(echo "$project_time > $home_time" | bc -l) )); then
        log_info "$folder: Projeto mais recente -> copiando para home"
        if [[ "$DRY_RUN" == false ]]; then
            rsync -av --delete "$project_path/" "$home_path/"
        fi
    else
        log_info "$folder: Sem alteracoes"
    fi
}

# Main
main() {
    echo "================================================"
    echo "  SYNC CLAUDE CONFIG"
    echo "  Mode: $MODE"
    echo "  Dry Run: $DRY_RUN"
    echo "================================================"
    echo ""

    check_dirs

    case $MODE in
        to-home)
            sync_folder "$PROJECT_CLAUDE" "$HOME_CLAUDE" ".claude"
            sync_folder "$PROJECT_CURSOR" "$HOME_CURSOR" ".cursor"
            ;;
        to-project)
            sync_folder "$HOME_CLAUDE" "$PROJECT_CLAUDE" ".claude"
            sync_folder "$HOME_CURSOR" "$PROJECT_CURSOR" ".cursor"
            ;;
        bidirectional)
            log_info "Sync bidirecional - mais recente vence"
            echo ""

            # Pastas a sincronizar
            FOLDERS=("agents" "commands" "rules" "skills")

            for folder in "${FOLDERS[@]}"; do
                sync_bidirectional "$folder" "$HOME_CLAUDE" "$PROJECT_CLAUDE"
            done

            # .cursor/agents
            if [[ -d "$HOME_CURSOR/agents" || -d "$PROJECT_CURSOR/agents" ]]; then
                sync_bidirectional "agents" "$HOME_CURSOR" "$PROJECT_CURSOR"
            fi
            ;;
    esac

    echo ""
    log_success "Sync completo!"

    if [[ "$DRY_RUN" == true ]]; then
        log_warn "Modo dry-run - nenhuma alteracao foi feita"
    fi
}

main
