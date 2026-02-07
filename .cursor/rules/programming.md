# Programming Rules

**Regras gerais de programacao. Para detalhes especificos, consultar as skills correspondentes.**

---

## Skills Disponiveis

**SEMPRE consultar as skills antes de implementar:**

### Backend
- **FastAPI:** `skills/backend/fastapi/SKILL.md`
- **Django:** `skills/backend/django/SKILL.md`
- **Python:** `skills/backend/python/SKILL.md`
- **Node.js:** `skills/backend/nodejs/SKILL.md`

### Frontend
- **React:** `skills/frontend/react/SKILL.md`
- **CSS:** `skills/frontend/css/SKILL.md`

### Infrastructure
- **Docker Compose:** `skills/infrastructure/docker-compose/SKILL.md`
- **Docker Execution:** `skills/infrastructure/docker-execution/SKILL.md`
- **Docker Entrypoint:** `skills/infrastructure/docker-entrypoint/SKILL.md`
- **Dockerfile Generator:** `skills/infrastructure/dockerfile-generator/SKILL.md`
- **Makefile:** `skills/infrastructure/makefile/SKILL.md`
- **Deployment:** `skills/infrastructure/deployment/SKILL.md`

### Workflow
- **Spec-Driven Core:** `skills/workflow/spec-driven-core/SKILL.md`
- **Code Modification:** `skills/workflow/code-modification/SKILL.md`
- **Ruff (Linter/Formatter):** `skills/workflow/ruff/SKILL.md`
- **Test Runner:** `skills/workflow/test-runner/SKILL.md`
- **Browser Testing:** `skills/workflow/browser-testing/SKILL.md`
- **CHANGELOG:** `skills/workflow/changelog/SKILL.md`
- **Commit Workflow:** `skills/workflow/commit-workflow/SKILL.md`
- **Code Review:** `skills/workflow/code-review/SKILL.md`
- **Cursor Handoff:** `skills/workflow/cursor-handoff/SKILL.md`
- **ADR Writer:** `skills/workflow/adr-writer/SKILL.md`
- **Acceptance Writer:** `skills/workflow/acceptance-writer/SKILL.md`
- **Requirements Extractor:** `skills/workflow/requirements-extractor/SKILL.md`

### Documentation
- **Postman:** `skills/documentation/postman/SKILL.md`
- **Postman Execution:** `skills/documentation/postman-execution/SKILL.md`
- **Diagram Generation:** `skills/documentation/diagram-generation/SKILL.md`

### Integration
- **Notion:** `skills/integration/notion/SKILL.md`

---

## Regras Criticas

### 1. Modificacao de Codigo

**CRITICO:** So alterar o que foi explicitamente solicitado.
- Ver: `skills/workflow/code-modification/SKILL.md`

### 2. Migrations

**PROIBICAO ABSOLUTA:**
- NUNCA alterar migrations ja aplicadas (Django ou Alembic)
- NUNCA editar arquivos de migration existentes
- NUNCA deletar migrations antigas
- SEMPRE criar nova migration para alteracoes

**Razao:** Alterar migrations anteriores nao tem efeito no banco ja migrado.

### 3. Multiplas Classes

**Quando um modulo tem mais de uma classe, cada classe deve estar em um arquivo separado:**
- Ver: `skills/backend/fastapi/SKILL.md` e `skills/backend/django/SKILL.md`

### 4. Emojis

**PROIBIDO em codigo, documentacao tecnica, scripts, configuracoes.**
- Permitido apenas em: README.md principal

### 5. Testes

**Cobertura minima: 90% por arquivo (meta: 100%).**
- Ver: `skills/workflow/test-runner/SKILL.md`

### 6. Git

- NUNCA fazer commit sem permissao explicita
- NUNCA fazer push sem permissao explicita
- SEMPRE mostrar preview antes de commitar
- SEMPRE usar conventional commits
- Ver: `skills/workflow/commit-workflow/SKILL.md`

### 7. Seguranca Docker

- NUNCA expor variaveis sensiveis em `environment:`
- SEMPRE usar `env_file:` para secrets
- Ver: `skills/infrastructure/docker-compose/SKILL.md`

---

## Agents Disponiveis

| Agent | Responsabilidade |
|-------|------------------|
| `code-reviewer` | Revisao de codigo (qualidade, seguranca, padroes) |
| `test-runner` | Execucao de testes (pytest, Playwright, cobertura) |
| `git-workflow` | Gerenciamento de branches, PRs, conventional commits |
| `plan-lead` | Orquestrador Spec-Driven (fases 0-6) |
| `commit-helper` | Preparacao de commits |
| `deploy-manager` | Deploy e operacoes de infraestrutura |

---

## Commands Disponiveis

| Command | Descricao |
|---------|-----------|
| `/test` | Executar testes |
| `/review` | Revisar codigo |
| `/commit` | Preparar commit |
| `/plan` | Iniciar planejamento Spec-Driven |
| `/plan_next` | Avancar fase no Spec-Driven |
| `/spec_lint` | Verificar qualidade das specs |
| `/handoff` | Transicao Cursor <-> Claude Code |

---

**Para detalhes completos, sempre consultar as skills especificas.**
