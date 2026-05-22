---
name: implementation-plan-format
description: >
  Formato canônico do arquivo implementation_plan.md gerado pelo Project Planner.
  Referenciado pelo Sprint Planner, Orchestrator e pipeline-decision.
---

# Implementation Plan Format — Formato do implementation_plan.md

## Template

```markdown
# Implementation Plan — [Projeto]
> Versão: N | Data: [data] | Total de sprints: N

## Visão Geral
[3-5 frases]

## Diagrama Gantt
[mermaid gantt]

## Épicos
### Épico N — [nome]
[descrição + sprints]

## Sprints
### Sprint N — [nome]
- Goal: [uma frase]
- Escopo macro: [funcionalidades — sem detalhar tarefas]
- Dependências: [sprint X ou nenhuma]
- Estimativa: [N semanas]
- RFs cobertos: [RF-01, RF-02]

## Decisões Arquiteturais
## Riscos do Projeto
```

## Regras

- Nunca detalhe tarefas individuais — escopo macro apenas
- Toda sprint com goal e RFs rastreados
- Estimativas conservadoras (em semanas para o plano macro)
- Diagrama Gantt em Mermaid para visualização temporal
- Épicos agrupam RF/RN em temas (ex: Autenticação, Cadastro, Relatórios)

## Relação com iteration_N.md

O `implementation_plan.md` define o **plano macro** (sprints, épicos, dependências).
O `iteration_N.md` detalha **UMA sprint específica** em tarefas atômicas.

> Ver skill `iteration-plan-format` para o formato do arquivo de detalhamento.
