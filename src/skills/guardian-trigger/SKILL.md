---
name: guardian-trigger
description: >
  Sistema de gatilho do Modo Guardian: detecta entropia no projeto e
  define ações de estabilização. Usado pelo Orchestrator para acionar
  iterações Guardian a cada 3-5 sprints ou quando gatilhos automáticos
  são detectados.
---

# Guardian Trigger — Gatilho do Modo Guardian

O Modo Guardian protege o projeto contra a entropia.

## Gatilhos Automáticos

- Detecção de "feature creep" (aumento de escopo descontrolado)
- Modelos ou entidades duplicadas
- Responsabilidades pouco claras (código confuso)
- Aumento da dívida técnica
- Curva de complexidade crescente

## Ações de Iteração Guardian

- Refatorar nomenclatura
- Simplificar o domínio
- Consolidar serviços
- Remover abstrações mortas (código não utilizado)
- Revisar o modelo de dados

## Regra Obrigatória

A estabilização Guardian deve ocorrer a cada **3 a 5 iterações**.

## Quando o Orchestrator Deve Acionar

1. O `system-health-protocol.md` indica 3+ itens "Em Risco" em qualquer seção.
2. Passaram-se 3-5 sprints sem iteração Guardian.
3. Qualquer gatilho automático é detectado por qualquer agente (reportado ao Orchestrator via skill **auto-delegation**).

## Procedimento

1. Orchestrator interrompe tarefas atuais.
2. Delega ao **CTO** para análise da entropia e plano de estabilização.
3. CTO executa as ações de Iteração Guardian.
4. Ao concluir, CTO reporta ao Orchestrator (skill **auto-delegation**).
5. Orchestrator chama o **Summarizer** para atualizar `_context.md`.
6. Pipeline normal é retomado.
