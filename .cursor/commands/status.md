# /status - Visao Consolidada do Ambiente

## Quando Usar

Para obter uma visao consolidada de:
- Status dos 3 VPS Hostinger
- Tarefas pendentes no Notion
- PRs abertos nos repositorios
- Deploys recentes

## Uso

```
/status [opcoes]
```

### Exemplos
- `/status` - Status completo
- `/status --vps` - Apenas status dos VPS
- `/status --notion` - Apenas tarefas Notion
- `/status --git` - Apenas PRs abertos
- `/status expenseiq` - Status de projeto especifico

## Informacoes Coletadas

### 1. VPS Health Check

| Projeto | IP | Endpoint |
|---------|-----|----------|
| ExpenseIQ | 72.61.47.86 | /health |
| KPI Dashboard | 72.62.9.247 | /health/ |
| Portfolio | 69.62.98.94 | api.lucasbiason.com/health |

**Verificacoes:**
- Container status (docker compose ps)
- Endpoint health
- Uso de disco
- Ultimos logs (erros)

### 2. Notion Tasks (MCP)

**Bases monitoradas:**
- Work (trabalho)
- Studies (estudos)
- Personal (pessoal)

**Filtros:**
- Status = "In Progress" ou "To Do"
- Due date <= hoje + 7 dias

### 3. Git PRs

**Repositorios:**
- astracodebr/expenseiq
- astracodebr/redecomunita
- lucasbiason/portfolio-suite

**Informacoes:**
- PRs abertos
- Reviews pendentes
- CI status

## Workflow

### Status Completo

```bash
# 1. Health check VPS
for vps in expenseiq kpi portfolio; do
  curl -s http://<ip>/health
done

# 2. Notion tasks (via MCP)
# Usa notion-manager agent

# 3. Git PRs
gh pr list --repo astracodebr/expenseiq
gh pr list --repo astracodebr/redecomunita
```

### Status Rapido (--quick)

Apenas health check dos endpoints, sem detalhes.

## Formato de Saida

```
=== STATUS GERAL ===
Data: 2026-02-06 17:30 (GMT-3)

--- VPS HEALTH ---
[OK] ExpenseIQ (72.61.47.86)
  - Containers: 4/4 running
  - Health: OK
  - Disk: 45% used

[OK] KPI Dashboard (72.62.9.247)
  - Containers: 3/3 running
  - Health: OK
  - Disk: 32% used

[WARN] Portfolio (69.62.98.94)
  - Containers: 5/5 running
  - Health: OK
  - Disk: 78% used (!)

--- NOTION TASKS ---
Work: 3 pendentes
  - [HIGH] Deploy ExpenseIQ v2.1 (due: hoje)
  - [MED] Review KPI reports (due: amanha)
  - [LOW] Docs update (due: 3 dias)

Studies: 1 pendente
  - [MED] Curso FastAPI (due: 5 dias)

--- GIT ---
PRs abertos: 2
  - expenseiq#45: feat: add export (ready for review)
  - expenseiq#43: fix: login bug (changes requested)

Reviews pendentes: 1
  - expenseiq#44: refactor: api routes

===================
```

## Integracao com Agents

Este command utiliza:
- **deploy-manager**: Para verificar status VPS
- **notion-manager**: Para buscar tarefas
- **git-workflow**: Para listar PRs

## Script Auxiliar

O command usa o script:
`core/scripts/infrastructure/health_monitor.py`

Para executar via Makefile:
```bash
make health-all
```

## Referencias

- **Deploy Manager:** `agents/deploy-manager.md`
- **Notion Manager:** `agents/notion-manager.md`
- **Health Monitor:** `core/scripts/infrastructure/health_monitor.py`
- **VPS Config:** `config/cicd/projects/`
