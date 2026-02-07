# /new-feature - Iniciar Nova Feature

## Quando Usar

Para iniciar o desenvolvimento de uma nova feature seguindo o workflow padrao.

## Uso

```
/new-feature <nome-da-feature> [projeto]
```

### Exemplos
- `/new-feature user-export` - Nova feature no projeto atual
- `/new-feature payment-integration expenseiq` - Feature em projeto especifico
- `/new-feature dark-mode --spec` - Iniciar com Spec-Driven

## Workflow

### 1. Criar Branch

```bash
# Formato: feat/<nome-da-feature>
git checkout -b feat/<nome-da-feature>
```

**Convencoes de nome:**
- Usar kebab-case
- Maximo 50 caracteres
- Descritivo mas conciso

### 2. (Opcional) Criar Spec

Se usar `--spec`, criar arquivo de especificacao:

```bash
mkdir -p specs/features
touch specs/features/<nome-da-feature>.md
```

**Template da Spec:**
```markdown
# Feature: <Nome>

## Contexto
[Por que essa feature e necessaria?]

## Requisitos
- [ ] Requisito 1
- [ ] Requisito 2

## Criterios de Aceitacao
- [ ] Dado X, quando Y, entao Z

## Design
[Como sera implementado?]

## Tarefas
- [ ] Tarefa 1
- [ ] Tarefa 2
```

### 3. Desenvolver

- Seguir padroes do projeto
- Commits convencionais: `feat: descricao`
- Testes para cada funcionalidade

### 4. Criar PR

Usar template padrao do projeto.

## Checklist Pre-Feature

- [ ] Branch criada a partir de main/developer
- [ ] Nome da branch segue convencao
- [ ] Spec criada (se aplicavel)
- [ ] Entendimento claro dos requisitos

## Commits Convencionais

```
feat: add user export functionality
feat(api): implement export endpoint
feat(ui): add export button to dashboard
```

## Integracao

Este comando prepara o ambiente para:
- **plan-lead**: Se usar `--spec`
- **backend-developer** ou **frontend-developer**: Para implementacao
- **test-runner**: Para validacao
- **git-workflow**: Para commits e PR

## Referencias

- **Git Workflow:** `agents/git-workflow.md`
- **Plan Lead:** `agents/plan-lead.md`
- **Spec-Driven:** `skills/workflow/spec-driven-core/SKILL.md`
