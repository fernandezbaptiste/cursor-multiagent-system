# /plan_next - Avançar uma fase no Spec-Driven

## Quando Usar
Quando já existe output de uma fase e você quer avançar para a próxima (ex.: FRs prontos → critérios de aceite; aceite pronto → NFR; etc.).

## O Que Faz
1. Identifica a última fase concluída (contexto, requisitos, aceite, NFR, design, validação)
2. Executa a próxima fase conforme **spec-driven-core** (Phase 1 → 2 → … → 6)
3. Roteia para a skill apropriada quando aplicável:
   - FRs existem → acceptance-writer
   - Aceite existe → NFR (Phase 4)
   - Decisão de design → adr-writer
   - Texto/caos → requirements-extractor
   - Docs bagunçados → spec-normalizer
   - Código legado → legacy-specifier
4. Cria ou atualiza artefatos na estrutura canônica `spec/`

## Fases (ordem)

| Fase | Nome              | Artefatos principais                          |
|------|-------------------|-----------------------------------------------|
| 0    | Input analysis    | Resumo, Open Questions                        |
| 1    | Context           | system-context, problem-statement, glossary   |
| 2    | Requirements      | prd, functional-requirements                 |
| 3    | Acceptance        | acceptance-criteria                           |
| 4    | NFR               | non-functional-requirements                   |
| 5    | Design            | architecture, api-contracts, data-model, ADRs |
| 6    | Validation        | open-questions, assumptions, risks            |

## Output Esperado

- Artefatos da nova fase em `spec/<pasta>/`
- Atualização de `spec/99-meta/` (open-questions, assumptions, risks) quando relevante
- Indicação da próxima fase ou conclusão

## Regras

- Não pular fases
- Se informação faltar, marcar UNKNOWN e abrir Open Question
- Não implementar código

## Referências

- **Agent:** `.cursor/agents/plan-lead.md`
- **Skill:** `skills/workflow/spec-driven-core/SKILL.md`
