# /plan - Iniciar planejamento Spec-Driven

## Quando Usar
Ao iniciar planejamento de um novo projeto, feature ou sistema. Ativa o Plan Lead e o processo Spec-Driven (fases 0–6).

## O Que Faz
1. Ativa o agente **plan-lead** e a skill **spec-driven-core**
2. Executa **Phase 0 — Input analysis**: identifica o que o input é, o que não é, known unknowns
3. Propõe ou confirma a estrutura de pastas `spec/` (ou `docs/specs/`)
4. Não implementa código; produz apenas artefatos de especificação

## Estrutura padrão de spec

```
spec/   (ou docs/specs/)
  00-context/       system-context, problem-statement, glossary
  10-requirements/  prd, functional-requirements, acceptance-criteria, nfr
  20-design/        architecture, api-contracts, data-model
  30-features/      FEATURE-001/ { spec, acceptance, test-plan }
  90-decisions/     ADR-0001, ADR-0002
  99-meta/          open-questions, assumptions, risks
```

## Output Esperado

- Resumo do input (Phase 0)
- Lista de Open Questions (OQ-xxx) quando houver incertezas
- Proposta de estrutura `spec/` com READMEs ou arquivos iniciais
- Indicação da próxima fase (Phase 1 — Context)

## Regras

- Não pular fases
- Não inventar requisitos; marcar incógnitas como UNKNOWN
- Para avançar: use `/plan_next` ou peça explicitamente a próxima fase

## Referências

- **Agent:** `.cursor/agents/plan-lead.md`
- **Skill:** `skills/workflow/spec-driven-core/SKILL.md`
- **KB:** engineering-knowledge-base `Processos/spec-driven-development/`
