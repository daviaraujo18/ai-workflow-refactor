---
name: delivery-format
description: >
  Formato canônico de entrega para todos os agentes do AI Workflow.
  Define a estrutura do bloco de saída ao concluir uma tarefa.
---

# Delivery Format — Formato de Entrega

## Formato Padrão (todos os agentes exceto Orchestrator)

```
✅ [AGENTE] concluído.
[Métricas-chave: 1-2 linhas com dados essenciais]

Próxima Ação: Orchestrator avalia o estado e decide o próximo passo.
```

## Formato Estendido (Brainstorm e Orchestrator)

### Brainstorm

```
✅ Brainstorm concluído.
Documentos gerados: [lista]
Decisões registradas: [lista]
Lacunas: [lista ou nenhuma]

Próxima Ação: Orchestrator deve decidir o próximo passo do pipeline.

📥 Insumos: [lista de arquivos consultados]
📤 Entregável esperado: Orchestrator avalia estado e delega próximo agente
⚠️ Alertas: [lacunas / contradições — se houver]
```

### Orchestrator

```
📋 Estado atual: [2-3 frases descrevendo a situação identificada no pipeline]
🎯 Situação correspondente: [linha da tabela da skill pipeline-decision]
👉 Próximo agente: [agente identificado]

Próxima Ação:
[Agente] deve [ação conforme a skill pipeline-decision].

📥 Insumos: [lista exata de arquivos consultados]
📤 Entregável esperado: [descrição do que o agente delegado deve produzir]
⚠️ Alertas: [_context.md desatualizado / pendências — se houver]
```

## Regras

- Toda entrega termina com **Próxima Ação** apontando para o Orchestrator (exceto o próprio Orchestrator, que aponta para o próximo agente)
- Métricas variam por agente — use as que fazem sentido para a tarefa
- Após a entrega, execute a skill `auto-delegation`
