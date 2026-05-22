---
name: estimation-scale
description: >
  Escala de estimativa usada pelo Sprint Planner para tarefas no iteration_N.md.
  Define pontos, equivalentes temporais e regra de quebra.
---

# Estimation Scale — Escala de Estimativa

## Escala de Pontos

| Pontos | Equivalente | Exemplos |
|--------|-------------|----------|
| 1 | Horas | Fix de CSS, ajuste de texto, migração simples |
| 2 | Meio dia | Adicionar campo com validação, endpoint CRUD simples |
| 3 | 1 dia | Feature com lógica de negócio moderada, integração com API existente |
| 5 | 2-3 dias | Feature com múltiplas entidades, fluxo com estados, relatório complexo |
| 8 | 1 semana | Épico pequeno, refatoração estrutural, integração com serviço novo |

## Regra de Quebra

> **Tarefas com mais de 5 pontos DEVEM ser quebradas em subtarefas.**

Uma tarefa de 8 pontos = duas subtarefas de 3-5 pontos.

## Estimativa Macro vs. Tarefa

| Nível | Unidade | Quem estima | Onde |
|-------|---------|-------------|------|
| Sprint (macro) | Semanas | Project Planner | `implementation_plan.md` |
| Tarefa (detalhe) | Pontos | Sprint Planner | `iteration_N.md` |

## Fatores de Ajuste

- Complexidade técnica (stack desconhecida, algoritmos não triviais) → +1-2 pontos
- Dependência externa (API de terceiro, integração legada) → +1-2 pontos
- Incerteza de requisitos → quebre em tarefas de investigação + implementação
