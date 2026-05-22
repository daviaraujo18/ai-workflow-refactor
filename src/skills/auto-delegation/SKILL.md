---
name: auto-delegation
description: >
  Procedimento canônico de reporte de resultado ao Orchestrator que chamou o agente.
  O fluxo é: Orchestrator → chama agente via task → agente executa → devolve resultado ao Orchestrator.
  Todo agente (exceto Orchestrator) DEVE usar este skill ao concluir seu trabalho.
---

# Auto-Delegation — Reportar ao Orchestrator

## Regra

> **O Orchestrator coordena. Agentes executam e reportam de volta.**
>
> Fluxo: `Orchestrator` → chama agente via `task` → agente executa → agente devolve resultado ao `Orchestrator`.
>
> Nenhum agente chama outro diretamente — todo resultado volta ao Orchestrator que o chamou.

Ao concluir sua tarefa, todo agente (exceto Orchestrator) DEVE reportar o resultado de volta ao **Orchestrator** usando a ferramenta `task`.

## Procedimento

1. Finalize sua entrega (código, documentação, relatório, etc.)
2. Formate a entrega conforme a skill `delivery-format`
3. Reporte imediatamente ao Orchestrator que o chamou:

```bash
/task subagent_type=orchestrator prompt="[AGENTE] concluído. [Resumo do resultado]. Avalie o estado do projeto e decida o próximo passo."
```

## Template por Agente

| Agente | Prompt de reporte |
|--------|-------------------|
| Brainstorm | `Brainstorm concluído. Documentos gerados: [lista]. Avalie o estado do projeto e decida o próximo passo.` |
| Summarizer | `Summarizer concluído. Pastas atualizadas: [lista]. Avalie o estado do projeto e decida o próximo passo.` |
| Project Planner | `Project Planner concluído. implementation_plan.md criado: N sprints \| N épicos. [Pendências se houver]. Avalie o estado e decida o próximo passo.` |
| Sprint Planner | `Sprint Planner concluído. Sprint N: N tarefas \| N pontos \| N devs. [Pendências se houver]. Avalie o estado e decida o próximo passo.` |
| Code Specialist | `Code Specialist concluído. Tarefa N.X: [implementação / rastreabilidade]. Arquivos: [lista]. Avalie o estado e decida o próximo passo.` |
| Code Reviewer | `Code Reviewer concluído. Tarefa N.X: [Aprovado / Rejeitado / Ajustes]. Blockers: N \| Sugestões: N. Avalie o estado e decida o próximo passo.` |
| Bug Finder | `Bug Finder concluído. Tarefa N.X: N bugs (🔴 X / 🟠 Y / 🟡 Z / 🟢 W). Relatório: docs/quality/bug_report_[ITER]_[DEV].md. Avalie o estado e decida o próximo passo.` |
| CTO | `CTO concluído. Arquivos atualizados: [lista]. Decisões/ADRs: [lista]. Avalie o estado do projeto e decida o próximo passo.` |

## O que NÃO fazer

- ❌ Chamar outro agente diretamente (ex: Code Reviewer → Bug Finder)
- ❌ Apenas sugerir o comando sem executá-lo
- ❌ Decidir o próximo agente — isso é papel do Orchestrator via `pipeline-decision`
- ❌ Reportar a um agente diferente daquele que o chamou
