---
name: service-level-config
description: >
  Definição canônica dos parâmetros SUGGESTION_LEVEL e BUG_LEVEL.
  Controla o nível de correções que o Code Specialist deve atender.
  Valores definidos na Seção 2 do AGENTS.md da raiz do projeto.
---

# Service Level Config

## Onde Ler

Os valores vigentes estão na **Seção 2** do `AGENTS.md` na raiz do projeto.
Sempre consulte o `AGENTS.md` antes de tomar decisões baseadas em nível.

## SUGGESTION_LEVEL

Controla quais apontamentos do Code Reviewer o Code Specialist deve atender.

### SUGGESTION_LEVEL=1 (padrão)

| Tipo de apontamento | Ação |
|---------------------|------|
| Blockers (🔴) | Code Specialist **deve corrigir** |
| Sugestões de Melhoria (🟡) | Code Specialist **deve corrigir** |
| Sugestões de Qualidade/Débito (🟠) | **CTO registra** como débito técnico no `iteration_N.md` |
| Elogios (🟢) | Nenhuma ação |

### SUGGESTION_LEVEL=2

| Tipo de apontamento | Ação |
|---------------------|------|
| Blockers (🔴) | Code Specialist **deve corrigir** |
| Sugestões de Melhoria (🟡) | Code Specialist **deve corrigir** |
| Sugestões de Qualidade (🟠) | Code Specialist **deve corrigir** |
| Apenas débito técnico explícito | **CTO registra** no `iteration_N.md` |

## BUG_LEVEL

Controla quais bugs do Bug Finder o Code Specialist deve corrigir.

### BUG_LEVEL=1 (padrão)

| Severidade | Ação |
|------------|------|
| 🔴 Crítico | Code Specialist **deve corrigir** |
| 🟠 Alto | Code Specialist **deve corrigir** |
| 🟡 Médio | Registrar como **débito técnico** no `iteration_N.md` |
| 🟢 Baixo | Registrar como **débito técnico** no `iteration_N.md` |
| ⚪ Info | Registrar como **débito técnico** no `iteration_N.md` |

### BUG_LEVEL=2

| Severidade | Ação |
|------------|------|
| 🔴 Crítico | Code Specialist **deve corrigir** |
| 🟠 Alto | Code Specialist **deve corrigir** |
| 🟡 Médio | Code Specialist **deve corrigir** |
| 🟢 Baixo | Code Specialist **deve corrigir** |
| ⚪ Info | Registrar como **débito técnico** no `iteration_N.md` |

## Impacto no Pipeline

O Orchestrator usa estes parâmetros na skill `pipeline-decision` para decidir:
- Após Code Review: se Code Specialist corrige ou se CTO registra débitos
- Após Bug Finder: se Code Specialist corrige ou se CTO registra débitos
