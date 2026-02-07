.PHONY: help validate test clean install setup pre-commit-install postman-generate postman-test postman-validate postman-update health-all sync-claude db-backup-all notion-sync changelog

help:
	@echo "═══════════════════════════════════════════════"
	@echo "       CURSOR MULTIAGENT SYSTEM - MAKEFILE"
	@echo "═══════════════════════════════════════════════"
	@echo ""
	@echo "Available Targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-25s\033[0m %s\n", $$1, $$2}'

validate: ## Validar configuração e segurança
	@./core/scripts/infrastructure/validate.sh

test: ## Executar testes (se existirem)
	@echo "No tests configured yet"

install: ## Instalar dependências
	@pip install -r requirements.txt

setup: ## Setup inicial do projeto
	@./core/scripts/infrastructure/setup.sh

pre-commit-install: ## Instalar pre-commit hooks
	@pip install pre-commit
	@pre-commit install
	@echo "Pre-commit hooks instalados"

clean: ## Limpar arquivos temporários
	@python core/scripts/workflow/cleanup_temp.py --execute

# Postman Commands
postman-generate: ## Converter OpenAPI/Swagger em collection Postman (OPENAPI=openapi.json OUTPUT=postman)
	@./core/scripts/workflow/postman-generate.sh $(OPENAPI) $(OUTPUT)

postman-test: ## Executar testes Postman com Newman (COLLECTION=postman/collection.json ENV=postman/environment.json)
	@./core/scripts/workflow/postman-test.sh $(COLLECTION) $(ENV)

postman-validate: ## Validar estrutura da collection Postman (COLLECTION=postman/collection.json)
	@./core/scripts/workflow/postman-validate.sh $(COLLECTION)

postman-update: ## Atualizar collection Postman a partir de OpenAPI (OPENAPI=openapi.json)
	@./core/scripts/workflow/postman-update.sh $(OPENAPI)

# Health Check Commands
health-all: ## Verificar health de todos os VPS
	@python core/scripts/infrastructure/health_monitor.py

health-quick: ## Health check rapido (apenas endpoints)
	@python core/scripts/infrastructure/health_monitor.py --quick

health-json: ## Health check em formato JSON
	@python core/scripts/infrastructure/health_monitor.py --json

# Sync Commands
sync-claude: ## Sincronizar ~/.claude/ com projeto (bidirecional)
	@./scripts/sync_claude_config.sh

sync-claude-to-home: ## Copiar projeto -> home
	@./scripts/sync_claude_config.sh --to-home

sync-claude-to-project: ## Copiar home -> projeto
	@./scripts/sync_claude_config.sh --to-project

# Database Backup Commands
db-backup-all: ## Backup de todos os bancos dos VPS
	@python core/scripts/infrastructure/db_backup.py

db-backup: ## Backup de VPS especifico (VPS=expenseiq)
	@python core/scripts/infrastructure/db_backup.py $(VPS)

# Notion Integration Commands
notion-pr-opened: ## Criar card Notion para PR (REPO=owner/repo PR=123)
	@python core/scripts/integration/notion_git_sync.py pr-opened --repo=$(REPO) --pr=$(PR)

notion-pr-merged: ## Atualizar card Notion para PR mergeado (REPO=owner/repo PR=123)
	@python core/scripts/integration/notion_git_sync.py pr-merged --repo=$(REPO) --pr=$(PR)

notion-pr-closed: ## Atualizar card Notion para PR fechado (REPO=owner/repo PR=123)
	@python core/scripts/integration/notion_git_sync.py pr-closed --repo=$(REPO) --pr=$(PR)

# Changelog Commands
changelog: ## Gerar changelog a partir dos commits
	@./scripts/generate_changelog.sh

changelog-unreleased: ## Gerar changelog apenas de commits sem tag
	@./scripts/generate_changelog.sh --unreleased

.DEFAULT_GOAL := help

