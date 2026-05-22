---
name: iteration-plan-format
description: >
  Formato canônico do arquivo iteration_N.md gerado pelo Sprint Planner.
  Múltiplos agentes leem e escrevem neste formato.
---

# Iteration Plan Format — Formato do iteration_N.md

## Template

```markdown
# Iteration N — [Nome]
> Status: 📋 Planejada | Período: [datas] | Goal: [frase] | RFs: [lista]

## Desenvolvedores
| Dev | Perfil | Foco |

## Backlog
### [ÁREA]
#### Tarefa N.X — [título]
- User Story: Como [perfil], quero [ação] para [benefício]
- Rastreabilidade: RF-XX
- Estimativa: N pontos | Atribuição: Dev N
- Dependências: [tarefa ou nenhuma]
- Critérios de aceite:
- [ ] [critério 1]
- [ ] [critério 2]
- Status: ⬜ Pendente

## Caminho Crítico
## Riscos
## Definição de Pronto
```

## Convenções de Status

| Status | Significado |
|--------|-------------|
| ⬜ Pendente | Ainda não iniciada |
| 🔵 Em Andamento | Sendo implementada |
| ✅ Implementado, ✅ Aprovado | Passou em review e bugs |
| ✅ Implementado, ❌ Rejeitado (B1, B2...) | Bloqueada por apontamentos |
| ✅ Concluída | Rastreabilidade completa, MR gerado |

## Seções de Qualidade (adicionadas por Code Reviewer e Bug Finder)

```markdown
## 📋 Relatório de Revisão — [Dev/Papel]
→ Ver: docs/quality/review_report_[ITER]_[DEV].md

## 🐛 Relatório de Bugs — [Dev/Papel]
→ Ver: docs/quality/bug_report_[ITER]_[DEV].md
```

## Débitos Técnicos (registrados pelo CTO)

```markdown
## Débitos Técnicos
- [ ] [descrição do débito] — Severidade: [🟠/🟡/🟢] — Tarefa: N.X
```
