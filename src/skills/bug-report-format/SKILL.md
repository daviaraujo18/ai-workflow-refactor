---
name: bug-report-format
description: >
  Formato canônico de registro de bug usado pelo Bug Finder.
  Cada bug segue este template dentro do relatório de qualidade.
---

# Bug Report Format — Formato de Registro de Bug

## Template de Bug Individual

```markdown
## Bug N — [título]
- Severidade: 🔴 Crítico / 🟠 Alto / 🟡 Médio / 🟢 Baixo / ⚪ Info
- RF/RN violado: RF-XX
- Passos:
  1. [passo 1]
  2. [passo 2]
  3. [passo 3]
- Atual: [o que acontece]
- Esperado: [o que deveria acontecer]
- Teste sugerido: [descrição do teste que reproduz o bug]
```

## Classificação de Severidade

| Severidade | Ícone | Critério |
|------------|-------|----------|
| Crítico | 🔴 | Perda de dados, segurança comprometida, funcionalidade principal inoperante |
| Alto | 🟠 | Funcionalidade importante com falha, sem workaround |
| Médio | 🟡 | Funcionalidade com falha, mas existe workaround |
| Baixo | 🟢 | Problema cosmético ou de usabilidade menor |
| Info | ⚪ | Observação sem impacto funcional |

## Regras

- Todo bug referencia o RF/RN violado (rastreabilidade)
- Passos devem ser reproduzíveis
- "Atual" vs "Esperado" devem ser objetivos e verificáveis
- "Teste sugerido" orienta o Code Specialist na correção

> Para o procedimento de salvamento do relatório completo, use a skill `quality-report-procedure`.
