# /new-fix - Iniciar Correcao de Bug

## Quando Usar

Para iniciar a correcao de um bug seguindo o workflow padrao.

## Uso

```
/new-fix <descricao-do-bug> [projeto]
```

### Exemplos
- `/new-fix login-timeout` - Corrigir bug no projeto atual
- `/new-fix api-500-error expenseiq` - Bug em projeto especifico
- `/new-fix payment-calc --issue=123` - Linkar com issue do GitHub

## Workflow

### 1. Criar Branch

```bash
# Formato: fix/<descricao-do-bug>
git checkout -b fix/<descricao-do-bug>
```

**Convencoes de nome:**
- Usar kebab-case
- Maximo 50 caracteres
- Descrever o problema, nao a solucao

### 2. Investigar

Antes de corrigir:
1. Reproduzir o bug
2. Identificar a causa raiz
3. Verificar se ha testes que deveriam ter pego

### 3. Corrigir

- Menor mudanca possivel
- Adicionar teste que reproduz o bug
- Verificar se nao quebra outros testes

### 4. Documentar

No commit e PR:
- O que estava errado
- Por que estava errado
- Como foi corrigido

### 5. Criar PR

Usar template padrao com foco em:
- Descricao do bug
- Causa raiz
- Solucao aplicada
- Testes adicionados

## Checklist Pre-Fix

- [ ] Bug reproduzido localmente
- [ ] Causa raiz identificada
- [ ] Branch criada a partir de main/developer
- [ ] Nome da branch segue convencao

## Commits Convencionais

```
fix: resolve login timeout issue
fix(auth): handle expired tokens correctly
fix(api): return proper error code for invalid input
```

## Severidade

Classificar o bug:
- **Critical**: Sistema inutilizavel, perda de dados
- **High**: Funcionalidade principal quebrada
- **Medium**: Funcionalidade secundaria afetada
- **Low**: Problema cosmetico ou edge case

## Template de Investigacao

```markdown
## Bug Report

**Descricao:** [O que acontece]
**Esperado:** [O que deveria acontecer]
**Reproducao:**
1. Passo 1
2. Passo 2
3. Bug ocorre

**Ambiente:**
- Versao: X.Y.Z
- Browser/OS: ...

**Causa Raiz:** [Identificada apos investigacao]
**Solucao:** [Proposta de correcao]
```

## Integracao

Este comando prepara o ambiente para:
- **code-reviewer**: Para validacao da correcao
- **test-runner**: Para garantir que o fix funciona
- **git-workflow**: Para commits e PR

## Referencias

- **Git Workflow:** `agents/git-workflow.md`
- **Code Reviewer:** `agents/code-reviewer.md`
- **Test Runner:** `agents/test-runner.md`
