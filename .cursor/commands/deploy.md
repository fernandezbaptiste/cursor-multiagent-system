# /deploy - Deploy em VPS Hostinger

## Quando Usar

Para fazer deploy de um dos 3 projetos gerenciados em VPS Hostinger.

## Projetos Disponiveis

| Projeto | IP | Servidor | Stack |
|---------|-----|----------|-------|
| **expenseiq** | 72.61.47.86 | srv1119385.hstgr.cloud | FastAPI + Django (microservicos) |
| **kpi** | 72.62.9.247 | srv1186207.hstgr.cloud | Django (monolito) |
| **portfolio** | 69.62.98.94 | srv1123683.hstgr.cloud | Node.js + React |

## Uso

```
/deploy <projeto> [opcoes]
```

### Exemplos
- `/deploy expenseiq` - Deploy do ExpenseIQ
- `/deploy kpi` - Deploy do KPI Dashboard
- `/deploy portfolio` - Deploy do Portfolio Suite
- `/deploy expenseiq --skip-migrate` - Deploy sem migrations
- `/deploy kpi --health-only` - Apenas verificar status

## Configuracoes por Projeto

### ExpenseIQ (72.61.47.86)

**Repositorio:** github.com/astracodebr/expenseiq
**Branch:** developer
**Diretorio:** /apps/expenseiq

**Comandos:**
```bash
ssh root@72.61.47.86
cd /apps/expenseiq
git pull origin developer
make up ENV=prod-host
make migrate ENV=prod-host
make logs ENV=prod-host
```

**Variaveis:** `HOSTINGER_EXPENSEIQ_PASSWORD`

---

### KPI Dashboard (72.62.9.247)

**Repositorio:** github.com/astracodebr/redecomunita
**Branch:** main
**Diretorio:** /apps/redecomunita

**Comandos:**
```bash
ssh root@72.62.9.247
cd /apps/redecomunita
git pull origin main
make rebuild-prod
make migrate
make health
```

**Variaveis:** `HOSTINGER_KPI_PASSWORD`

**URLs:**
- Dashboard: http://72.62.9.247/dashboard/
- Admin: http://72.62.9.247/admin/

---

### Portfolio Suite (69.62.98.94)

**Repositorio:** [verificar]
**Branch:** main
**Diretorio:** /opt/projects/portfolio-suite

**Comandos:**
```bash
ssh root@69.62.98.94
cd /opt/projects/portfolio-suite
git pull origin main
docker compose -f docker-compose.prod.yml up -d --build
cd backend && npx prisma migrate deploy && cd ..
```

**Variaveis:** `HOSTINGER_PORTFOLIO_PASSWORD`

**URLs:**
- Site: https://lucasbiason.com
- API: https://api.lucasbiason.com

## Workflow de Deploy

### 1. Pre-Deploy
- [ ] Verificar branch correta
- [ ] Rodar testes localmente
- [ ] Verificar migrations pendentes
- [ ] Fazer backup se necessario

### 2. Deploy
- [ ] Conectar via SSH
- [ ] Pull das alteracoes
- [ ] Rebuild containers
- [ ] Aplicar migrations
- [ ] Verificar logs

### 3. Pos-Deploy
- [ ] Health check
- [ ] Testar endpoints principais
- [ ] Verificar logs de erro
- [ ] Notificar equipe (se aplicavel)

## Regras Criticas

1. **NUNCA fazer deploy sem solicitacao explicita**
2. **SEMPRE fazer backup antes de migrations**
3. **SEMPRE verificar health apos deploy**
4. **NUNCA expor credenciais no chat**
5. **Carregar senhas de `.env.passwords`**

## Troubleshooting

### Servico nao inicia
1. Verificar logs: `make logs` ou `docker compose logs`
2. Verificar variaveis de ambiente
3. Verificar conexao com banco
4. Verificar portas disponiveis

### Migration falha
1. Fazer backup do banco
2. Verificar estado atual
3. Verificar conexao
4. Aplicar correcao e tentar novamente

### Health check falha
1. Verificar se containers estao rodando
2. Verificar endpoints
3. Verificar dependencias (Redis, DB)
4. Verificar logs detalhados

## Referencias

- **Skill:** `skills/infrastructure/deployment/SKILL.md`
- **CICD Config:** `config/cicd/README.md`
- **ExpenseIQ:** `config/cicd/projects/expenseiq.md`
- **KPI:** `config/cicd/projects/kpi-comunita.md`
- **Portfolio:** `config/cicd/projects/portfolio-suite.md`
