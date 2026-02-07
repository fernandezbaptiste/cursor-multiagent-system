---
name: programming
description: Programming rules and standards for all development work. Always applies to all code-related tasks. Use proactively when writing code, reviewing code, or making technical decisions.
alwaysApply: true
---

# Programming Rules

**Regras gerais de programação. Para detalhes específicos, consultar as skills correspondentes.**

---

## Skills Obrigatórias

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

### Workflow
- **Code Modification:** `skills/workflow/code-modification/SKILL.md` ⚠️ CRÍTICO
- **Test Runner:** `skills/workflow/test-runner/SKILL.md` (cobertura mínima 90%, meta 100%)
- **Browser Testing:** `skills/workflow/browser-testing/SKILL.md` (Playwright MCP para testes no navegador)
- **CHANGELOG:** `skills/workflow/changelog/SKILL.md` (obrigatório em todos os projetos)
- **Commit Workflow:** `skills/workflow/commit-workflow/SKILL.md` (nunca co-author IA)
- **Code Review:** `skills/workflow/code-review/SKILL.md`
- **Emojis:** `skills/workflow/emojis/SKILL.md` (proibido em código)
- **Cursor Handoff:** `skills/workflow/cursor-handoff/SKILL.md`
- **Daily Standup:** `skills/workflow/daily-standup/SKILL.md`

### Documentation
- **Postman:** `skills/documentation/postman/SKILL.md`
- **Postman Execution:** `skills/documentation/postman-execution/SKILL.md`
- **Diagram Generation:** `skills/documentation/diagram-generation/SKILL.md`

### Integration
- **Notion:** `skills/integration/notion/SKILL.md`
- **My Local Place:** `skills/infrastructure/my-local-place/SKILL.md` (ferramentas locais: Redis, PostgreSQL, Kafka, Ollama, Evolution, etc.)

---

## Regras Críticas (Resumo)

### 1. Modificação de Código
**⚠️ CRÍTICO:** Só alterar o que foi explicitamente solicitado.
- Ver: `skills/workflow/code-modification/SKILL.md`

### 2. Migrations
**PROIBIÇÃO CRÍTICA:**
- ❌ **NUNCA** alterar migrations já aplicadas (Django ou Alembic)
- ❌ **NUNCA** editar arquivos de migration existentes
- ❌ **NUNCA** deletar migrations antigas
- ✅ **SEMPRE** criar nova migration para alterações

**Razão:** Alterar migrations anteriores não tem efeito no banco já migrado.

### 3. Múltiplas Classes
**Quando um módulo tem mais de uma classe, cada classe deve estar em um arquivo separado:**
- Ver: `skills/backend/fastapi/SKILL.md` e `skills/backend/django/SKILL.md`

### 4. Emojis
**PROIBIDO em código, documentação técnica, scripts, configurações.**
- Permitido apenas em: README.md e notebooks Jupyter (estudos)
- Ver: `skills/workflow/emojis/SKILL.md`

### 5. CHANGELOG
**OBRIGATÓRIO em todos os projetos.**
- Ver: `skills/workflow/changelog/SKILL.md`

### 6. Testes
**Cobertura mínima: 90% por arquivo (meta: 100%).**
- Ver: `skills/workflow/test-runner/SKILL.md`

---

## Referências Rápidas

### Templates
- **Django:** `core/templates/django/`
- **FastAPI:** `core/templates/fastapi-project/`
- **Entrypoints:** `core/templates/entrypoint/`
- **Database:** `core/templates/database/`
- **Cache:** `core/templates/cache/`

### Documentação Adicional
- **Postman:** `skills/documentation/postman/SKILL.md`
- **Quick Start API:** `core/templates/` (guia passo a passo)
- **Architecture:** Ver `skills/backend/fastapi/SKILL.md` e `skills/backend/django/SKILL.md`
- **DevOps:** Ver `skills/infrastructure/` (Docker, Makefile, Entrypoint)

---

**Para detalhes completos, sempre consultar as skills específicas.**
