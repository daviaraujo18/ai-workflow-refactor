---
name: boot-protocol
description: >
  Procedimento de leitura de contexto para inicialização de qualquer agente do AI Workflow.
  Define a hierarquia de leitura dos _context.md, fallbacks quando não existem,
  e como obter os valores de configuração do pipeline.
---

# Boot Protocol — Leitura de Contexto

## Hierarquia de Leitura

Ao iniciar qualquer sessão, siga esta ordem:

```
1. [OBRIGATÓRIO] [DOCS_PATH]governance/_context.md
2. [OBRIGATÓRIO] [DOCS_PATH]progress/_context.md
3. [SE EXISTIR]  [DOCS_PATH]inception/_context.md
4. [SE EXISTIR]  [DOCS_PATH]analysis/_context.md
5. [SE EXISTIR]  [DOCS_PATH]knowledge/_context.md
```

> `[DOCS_PATH]` é definido na **Seção 2** do `AGENTS.md` na raiz do projeto.

## Quando _context.md não existe

Se um `_context.md` obrigatório não existe:

1. Leia o mínimo dos arquivos originais daquela pasta.
2. Indique: **"Summarizer precisa ser rodado primeiro."**
3. Delegue ao Summarizer antes de prosseguir.

### Fallbacks por pasta

| Pasta | Arquivos originais (mínimo) |
|-------|-----------------------------|
| `progress/` | `implementation_plan.md`, `iteration_N.md` |
| `inception/` | `specification.md`, `architecture.md`, `ui_ux.md` |
| `governance/` | Arquivos em `governance/rules/` |

## Parâmetros de Pipeline

Os parâmetros `SUGGESTION_LEVEL` e `BUG_LEVEL` estão na **Seção 2** do `AGENTS.md` da raiz do projeto. Leia-os ao inicializar se o agente precisar tomar decisões baseadas em nível de correção.

## Quando ir nos arquivos originais

Mesmo com `_context.md` existente, acesse os originais quando:

- O `_context.md` indica "para detalhe de X, consulte `arquivo.md`"
- A tarefa exige conhecimento técnico específico
- Você identificou ambiguidade que o resumo não resolve
