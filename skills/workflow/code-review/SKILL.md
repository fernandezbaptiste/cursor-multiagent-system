---
name: code-review
description: >
  Structured code review checklist that checks diffs for security vulnerabilities,
  naming conventions, error handling, performance anti-patterns, and test coverage.
  Use when the user asks for a code review, PR review, pull request feedback,
  code quality assessment, review checklist, or diff analysis.
triggers:
  - code review
  - PR review
  - pull request feedback
  - review checklist
  - code quality
  - diff analysis
---

# Code Review

## Workflow

1. **Read the diff** - run `git diff` or `git diff --staged` to collect changed files
2. **Classify changes** - group files by category (logic, config, test, docs)
3. **Run checklist** - evaluate each section below against the diff
4. **Validate findings** - re-check each issue against actual code to discard false positives
5. **Assign severity** - tag every finding as critical / medium / low
6. **Generate report** - fill in the report template below

## Checklist

### 1. Funcionalidade
- [ ] Código faz o que deveria fazer
- [ ] Edge cases tratados (null, empty, negative, boundary)
- [ ] Comportamento consistente com padrões existentes

### 2. Qualidade
- [ ] Nomes descritivos (variáveis, funções, classes)
- [ ] Funções pequenas e focadas (< 50 linhas ideal)
- [ ] Sem código duplicado (DRY)
- [ ] Sem código morto/comentado

### 3. Segurança
- [ ] Sem credenciais hardcoded
- [ ] Input validation presente
- [ ] Sem SQL injection (raw string concat em queries)
- [ ] Sem XSS (dados não-escapados em HTML)
- [ ] Logs não expõem dados sensíveis

```python
# bad - string interpolation in query
cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
# fix - parameterized query
cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
```

### 4. Performance
- [ ] Sem N+1 queries (loop que dispara query por iteração)
- [ ] Recursos liberados corretamente
- [ ] Caching onde apropriado

```python
# bad - query per iteration
for order in orders:
    customer = db.query(Customer).get(order.customer_id)
# fix - batch load
customer_ids = [o.customer_id for o in orders]
customers = db.query(Customer).filter(Customer.id.in_(customer_ids)).all()
```

### 5. Tratamento de Erros
- [ ] Sem bare except (`except:` ou `except Exception` sem re-raise)
- [ ] Erros logados com contexto (ids, valores)
- [ ] Fallbacks para chamadas externas (timeout, retry)

### 6. Testes
- [ ] Testes existem para nova funcionalidade
- [ ] Testes passando
- [ ] Cobertura adequada (> 80% ideal)

## Severity

| Level | Criteria | Action |
|-------|----------|--------|
| Critical | Bugs, security holes, data loss risk | Blocks merge |
| Medium | Code smells, missing tests, perf issues | Fix before merge |
| Low | Style, docs, optional improvements | Nice to have |

## Report Template

```markdown
## Code Review: [descrição]

### Sumário
- **Arquivos:** X modificados
- **Linhas:** +Y / -Z
- **Issues:** A críticos, B médios, C baixos

### Críticos (bloqueia merge)
1. **[arquivo:linha]** Descrição
   - Problema: ...
   - Fix: ...

### Médios (deveria corrigir)
1. **[arquivo:linha]** Descrição

### Baixos (nice to have)
1. **[arquivo:linha]** Descrição

### Pontos Positivos
- ...

### Veredicto
- [ ] Aprovado
- [ ] Aprovado com ressalvas
- [ ] Precisa de correções
```
