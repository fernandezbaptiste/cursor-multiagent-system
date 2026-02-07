# /spec_lint - Verificação de qualidade das specs

## Quando Usar
Para checar consistência e qualidade das especificações: linguagem vaga, FR sem critérios de aceite, NFR sem métrica, rastreabilidade quebrada, etc.

## O Que Faz
1. Percorre a estrutura `spec/` (ou `docs/specs/`)
2. Aplica regras de qualidade (ver checklist abaixo)
3. Gera relatório em **spec/99-meta/spec-lint-report.md** (ou equivalente)
4. Não altera specs; apenas reporta issues

## Checklist de qualidade

### Linguagem e clareza
- [ ] Sem linguagem vaga ("rápido", "fácil", "melhor possível") sem definição
- [ ] Termos técnicos consistentes (glossário quando necessário)
- [ ] Cada requisito é observável e testável

### Requisitos funcionais
- [ ] Cada FR tem pelo menos um critério de aceite (Given/When/Then)
- [ ] FRs não contêm detalhes de implementação prematuros
- [ ] Escopo e exclusões explícitos

### NFR
- [ ] Cada NFR tem método de verificação (métrica, checklist, ferramenta)
- [ ] Performance, segurança, disponibilidade definidos quando aplicável

### Rastreabilidade
- [ ] PRD → FR → Acceptance → Design com referências cruzadas
- [ ] Open Questions, assumptions e risks em 99-meta atualizados

### Estrutura
- [ ] Pastas canônicas presentes (00-context, 10-requirements, 20-design, 30-features, 90-decisions, 99-meta)
- [ ] ADRs com status (PROPOSED/ACCEPTED/SUPERSEDED) e alternativas

## Output Esperado

```markdown
## Spec Lint Report
**Data:** YYYY-MM-DD
**Estrutura:** spec/ (ou docs/specs/)

### Resumo
- Issues críticos: N
- Avisos: N
- OK: N

### Issues por categoria
1. **[CRÍTICO]** FR-003 sem critérios de aceite em acceptance-criteria.md
2. **[MÉDIO]** NFR "performance" sem métrica em non-functional-requirements.md
3. **[BAIXO]** Termo "usuário" inconsistente (glossário ausente)

### Recomendações
1. Adicionar AC para FR-003
2. Definir métrica para performance (ex.: p95 < 200ms)
```

## Referências

- **Regras detalhadas:** engineering-knowledge-base `Processos/spec-driven-development/99-meta/spec-quality-rules.md`, `spec-lint-rules.md`
- **Skill:** `skills/workflow/spec-driven-core/SKILL.md` (Phase 6 — Validation)
