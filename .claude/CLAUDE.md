# Global Claude Code Configuration

Configuracao global do Claude Code. Skills, agents, commands e rules disponiveis para todos os projetos.

---

## Estrutura

```
~/.claude/
├── CLAUDE.md           # Este arquivo
├── agents/             # Agents tecnicos
├── commands/           # Comandos slash
├── rules/              # Regras globais
└── skills/             # Skills tecnicas
    ├── backend/        # FastAPI, Django, Python, Node.js
    ├── frontend/       # React, CSS
    ├── infrastructure/ # Docker, Makefile, Deployment
    ├── workflow/       # Spec-Driven, Commit, Review, Test
    ├── documentation/  # Postman, Diagrams
    └── integration/    # Notion
```

---

## Commands Disponiveis

| Comando | Arquivo | Descricao |
|---------|---------|-----------|
| `/test` | `commands/test.md` | Executar testes (pytest, Playwright) |
| `/review` | `commands/review.md` | Revisar codigo (qualidade, seguranca) |
| `/commit` | `commands/commit.md` | Preparar commit (conventional commits) |
| `/plan` | `commands/plan.md` | Iniciar planejamento Spec-Driven |
| `/plan_next` | `commands/plan_next.md` | Avancar fase no Spec-Driven |
| `/spec_lint` | `commands/spec_lint.md` | Verificar qualidade das specs |
| `/handoff` | `commands/handoff.md` | Transicao Cursor <-> Claude Code |

---

## Agents Disponiveis

| Agent | Arquivo | Responsabilidade |
|-------|---------|------------------|
| Backend Developer | `agents/backend-developer.md` | Python (FastAPI, Django), Node.js, APIs, databases |
| Frontend Developer | `agents/frontend-developer.md` | React, TypeScript, responsive design, accessibility |
| Code Reviewer | `agents/code-reviewer.md` | Revisao de codigo (qualidade, seguranca, padroes) |
| Deploy Manager | `agents/deploy-manager.md` | Deploy, infraestrutura, Docker, backups |
| Notion Manager | `agents/notion-manager.md` | Operacoes Notion via MCP, gestao de cards |
| Test Runner | `agents/test-runner.md` | Execucao de testes (pytest, Playwright, cobertura) |
| Plan Lead | `agents/plan-lead.md` | Orquestrador Spec-Driven (fases 0-6) |
| Git Workflow | `agents/git-workflow.md` | Branches, PRs, conventional commits |

---

## Skills por Categoria

### Backend

| Skill | Arquivo | Stack |
|-------|---------|-------|
| FastAPI | `skills/backend/fastapi/SKILL.md` | FastAPI, SQLAlchemy, Alembic |
| Django | `skills/backend/django/SKILL.md` | Django, DRF, JWT |
| Python | `skills/backend/python/SKILL.md` | Python idiomatico, async/await |
| Node.js | `skills/backend/nodejs/SKILL.md` | Express, NestJS |

### Frontend

| Skill | Arquivo | Stack |
|-------|---------|-------|
| React | `skills/frontend/react/SKILL.md` | React 18+, TypeScript, Hooks |
| CSS | `skills/frontend/css/SKILL.md` | Tailwind, CSS-in-JS |

### Infrastructure

| Skill | Arquivo | Uso |
|-------|---------|-----|
| Docker Compose | `skills/infrastructure/docker-compose/SKILL.md` | Orquestracao de containers |
| Makefile | `skills/infrastructure/makefile/SKILL.md` | Automacao de comandos |
| Docker Entrypoint | `skills/infrastructure/docker-entrypoint/SKILL.md` | Scripts de entrada |
| Dockerfile Generator | `skills/infrastructure/dockerfile-generator/SKILL.md` | Geracao de Dockerfiles |
| Docker Execution | `skills/infrastructure/docker-execution/SKILL.md` | Execucao em containers |
| Deployment | `skills/infrastructure/deployment/SKILL.md` | Deploy em producao |

### Workflow

| Skill | Arquivo | Uso |
|-------|---------|-----|
| Spec-Driven Core | `skills/workflow/spec-driven-core/SKILL.md` | Processo Spec-Driven (fases 0-6) |
| Commit Workflow | `skills/workflow/commit-workflow/SKILL.md` | Conventional commits |
| Code Review | `skills/workflow/code-review/SKILL.md` | Checklist de revisao |
| Test Runner | `skills/workflow/test-runner/SKILL.md` | pytest, Playwright |
| Ruff | `skills/workflow/ruff/SKILL.md` | Linter/Formatter Python |
| ADR Writer | `skills/workflow/adr-writer/SKILL.md` | Architecture Decision Records |
| Acceptance Writer | `skills/workflow/acceptance-writer/SKILL.md` | Criterios de aceite |
| Requirements Extractor | `skills/workflow/requirements-extractor/SKILL.md` | Extracao de requisitos |
| Spec Normalizer | `skills/workflow/spec-normalizer/SKILL.md` | Normalizacao de specs |
| Legacy Specifier | `skills/workflow/legacy-specifier/SKILL.md` | Specs de codigo legado |
| Changelog | `skills/workflow/changelog/SKILL.md` | Geracao de changelogs |
| Code Modification | `skills/workflow/code-modification/SKILL.md` | Regras de modificacao |
| Browser Testing | `skills/workflow/browser-testing/SKILL.md` | Testes com Playwright |
| Cursor Handoff | `skills/workflow/cursor-handoff/SKILL.md` | Transicao Cursor <-> Claude |
| Project Organization | `skills/workflow/project-organization/SKILL.md` | Organizacao de projeto |

### Documentation

| Skill | Arquivo | Uso |
|-------|---------|-----|
| Postman | `skills/documentation/postman/SKILL.md` | Colecoes Postman |
| Postman Execution | `skills/documentation/postman-execution/SKILL.md` | Execucao de colecoes |
| Diagram Generation | `skills/documentation/diagram-generation/SKILL.md` | Diagramas (Mermaid, PlantUML) |

### Integration

| Skill | Arquivo | Uso |
|-------|---------|-----|
| Notion | `skills/integration/notion/SKILL.md` | Integracao com Notion |

---

## Regras Criticas (Resumo)

### 1. Migrations
- NUNCA alterar migrations existentes
- SEMPRE criar nova migration

### 2. Multiplas Classes
- Uma classe por arquivo
- Modulo com `__init__.py` quando necessario

### 3. Git
- NUNCA commit/push sem permissao
- SEMPRE usar conventional commits
- SEMPRE mostrar preview antes

### 4. Testes
- Cobertura minima: 90%
- Meta: 100%

### 5. Seguranca Docker
- NUNCA expor secrets em `environment:`
- SEMPRE usar `env_file:`

### 6. Emojis
- PROIBIDO em codigo e specs
- Permitido apenas em README.md

---

## Spec-Driven Development (Fases)

| Fase | Nome | Artefatos |
|------|------|-----------|
| 0 | Input Analysis | Resumo, Open Questions |
| 1 | Context | system-context, problem-statement, glossary |
| 2 | Requirements | PRD, functional-requirements |
| 3 | Acceptance | acceptance-criteria (Given/When/Then) |
| 4 | NFR | non-functional-requirements (com metricas) |
| 5 | Design | architecture, api-contracts, data-model, ADRs |
| 6 | Validation | test-plan, open-questions resolvidas |

Use `/plan` para iniciar e `/plan_next` para avancar.

---

## Workflow Cursor + Claude Code

| Responsabilidade | Cursor | Claude Code |
|------------------|--------|-------------|
| Escrita de codigo | Principal | - |
| Refatoracao | Principal | - |
| Debug interativo | Principal | - |
| **Code Review** | - | Principal |
| **Testes** | - | Principal |
| **Git (commits, PRs)** | - | Principal |

---

## Referencias

- Rules: `rules/programming.md`
- Agents: `agents/README.md`
- Skills: `skills/README.md`

---

**Nunca incluir senhas ou dados sigilosos em regras, skills ou documentacao.**
