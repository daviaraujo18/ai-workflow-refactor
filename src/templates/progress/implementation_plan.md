# 🗓️ Plano de Sprints — {{PROJECT_NAME}}

> **Do início ao entregável final.**
> Baseado em: `specification.md`, `architecture.md`, `analysis/`, `progress/`, `knowledge/`

---

## Decisões Arquiteturais Registradas

| Tema | Decisão |
|------|---------|
| **Cadência** | Sprints fixas de **{{SPRINT_DURATION}}** |
| **Background Jobs** | {{BACKGROUND_JOBS}} |
| **Stack de Testes** | {{TEST_STACK}} |
| **Seeds** | {{SEED_STRATEGY}} |
| **Stack da Aplicação** | {{APP_STACK}} |
| **UI** | {{UI_FRAMEWORK}} |
| **Integrações** | {{INTEGRATIONS}} |
| **{{INTEGRATION_DETAIL_KEY}}** | {{INTEGRATION_DETAIL_VALUE}} |

> [!NOTE]
> {{ARCHITECTURAL_NOTE}}

---

## Visão Geral do Roadmap

```mermaid
gantt
    title Roadmap {{PROJECT_NAME}} (sprints de {{SPRINT_DURATION}})
    dateFormat YYYY-MM-DD
    axisFormat %d/%b

    section Concluídas
    Sprint 1 - {{SPRINT_1_TITLE}}  :done, s1, {{SPRINT_1_START}}, {{SPRINT_DURATION_DAYS}}d

    section Em Andamento
    Sprint 2 - {{SPRINT_2_TITLE}}  :active, s2, after s1, {{SPRINT_DURATION_DAYS}}d

    section Planejadas
    Sprint 3 - {{SPRINT_3_TITLE}}  :s3, after s2, {{SPRINT_DURATION_DAYS}}d
    Sprint 4 - {{SPRINT_4_TITLE}}  :s4, after s3, {{SPRINT_DURATION_DAYS}}d
    Sprint 5 - {{SPRINT_5_TITLE}}  :s5, after s4, {{SPRINT_DURATION_DAYS}}d
    Sprint N - {{SPRINT_N_TITLE}}  :sN, after s5, {{SPRINT_DURATION_DAYS}}d
```

### Status das Iterações

| # | Iteração / Sprint | Status | Detalhes |
|---|-------------------|:------:|----------|
| 1 | {{SPRINT_1_TITLE}} | [ ] | [`iteration_1.md`](./iteration_1.md) |
| 2 | {{SPRINT_2_TITLE}} | [ ] | [`iteration_2.md`](./iteration_2.md) |
| 3 | {{SPRINT_3_TITLE}} | [ ] | [`iteration_3.md`](./iteration_3.md) |
| 4 | {{SPRINT_4_TITLE}} | [ ] | Planejada |
| 5 | {{SPRINT_5_TITLE}} | [ ] | Planejada |
| N | {{SPRINT_N_TITLE}} | [ ] | Planejada |

---

## ✅ Sprint 1 — {{SPRINT_1_TITLE}} *(Concluída)*
> [*`iteration_1.md`*](./iteration_1.md)

- [x] {{SPRINT_1_TASK_1}}
- [x] {{SPRINT_1_TASK_2}}
- [x] {{SPRINT_1_TASK_3}}
- [x] {{SPRINT_1_TASK_4}}

---

## 🔄 Sprint 2 — {{SPRINT_2_TITLE}} *(Em Andamento)*
> [*`iteration_2.md`*](./iteration_2.md)

**Objetivo:** {{SPRINT_2_OBJECTIVE}}

### Atividades Priorizadas ⭐

| ⭐ | Atividade | Detalhes |
|---|-----------|---------| 
| [ ] | **{{ACTIVITY_1_TITLE}}** | {{ACTIVITY_1_DETAILS}} |
| [ ] | **{{ACTIVITY_2_TITLE}}** | {{ACTIVITY_2_DETAILS}} |
| [ ] | **{{ACTIVITY_3_TITLE}}** | {{ACTIVITY_3_DETAILS}} |
| [⭐] | **{{STARRED_ACTIVITY_TITLE}}** | {{STARRED_ACTIVITY_DETAILS}} |

### User Stories

| # | Story | RF/RN |
|---|-------|-------|
| 2.1 | {{STORY_2_1}} | {{STORY_2_1_REF}} |
| 2.2 | {{STORY_2_2}} | {{STORY_2_2_REF}} |
| 2.3 | {{STORY_2_3}} | {{STORY_2_3_REF}} |

### Critérios de Aceite
- {{ACCEPTANCE_CRITERION_1}}
- {{ACCEPTANCE_CRITERION_2}}
- {{ACCEPTANCE_CRITERION_3}}

### Entregáveis
- {{DELIVERABLE_1}}
- {{DELIVERABLE_2}}

---

## 📋 Sprint 3 — {{SPRINT_3_TITLE}}

**Objetivo:** {{SPRINT_3_OBJECTIVE}}

### Atividades Priorizadas ⭐

| ⭐ | Atividade | Detalhes |
|---|-----------|---------| 
| ⭐ | **{{ACTIVITY_1_TITLE}}** | {{ACTIVITY_1_DETAILS}} |
| ⭐ | **{{ACTIVITY_2_TITLE}}** | {{ACTIVITY_2_DETAILS}} |
| ⭐ | **{{ACTIVITY_3_TITLE}}** | {{ACTIVITY_3_DETAILS}} |

### User Stories

| # | Story | RF/RN |
|---|-------|-------|
| 3.1 | {{STORY_3_1}} | {{STORY_3_1_REF}} |
| 3.2 | {{STORY_3_2}} | {{STORY_3_2_REF}} |
| 3.3 | {{STORY_3_3}} | {{STORY_3_3_REF}} |

### Modelos Envolvidos
- {{MODEL_1}}
- {{MODEL_2}}
- {{MODEL_3}}

### Critérios de Aceite
- {{ACCEPTANCE_CRITERION_1}}
- {{ACCEPTANCE_CRITERION_2}}
- {{ACCEPTANCE_CRITERION_3}}

### Entregáveis
- {{DELIVERABLE_1}}
- {{DELIVERABLE_2}}

---

## 📋 Sprint 4 — {{SPRINT_4_TITLE}}

**Objetivo:** {{SPRINT_4_OBJECTIVE}}

### User Stories

| # | Story | RF/RN |
|---|-------|-------|
| 4.1 | {{STORY_4_1}} | {{STORY_4_1_REF}} |
| 4.2 | {{STORY_4_2}} | {{STORY_4_2_REF}} |
| 4.3 | {{STORY_4_3}} | {{STORY_4_3_REF}} |

### Critérios de Aceite
- {{ACCEPTANCE_CRITERION_1}}
- {{ACCEPTANCE_CRITERION_2}}

### Entregáveis
- {{DELIVERABLE_1}}
- {{DELIVERABLE_2}}

---

## 📋 Sprint 5 — {{SPRINT_5_TITLE}}

**Objetivo:** {{SPRINT_5_OBJECTIVE}}

### User Stories

| # | Story | RF/RN |
|---|-------|-------|
| 5.1 | {{STORY_5_1}} | {{STORY_5_1_REF}} |
| 5.2 | {{STORY_5_2}} | {{STORY_5_2_REF}} |
| 5.3 | {{STORY_5_3}} | {{STORY_5_3_REF}} |

### Critérios de Aceite
- {{ACCEPTANCE_CRITERION_1}}
- {{ACCEPTANCE_CRITERION_2}}

### Entregáveis
- {{DELIVERABLE_1}}
- {{DELIVERABLE_2}}

---

## 📋 Sprint N — {{SPRINT_N_TITLE}}

**Objetivo:** {{SPRINT_N_OBJECTIVE}}

### User Stories

| # | Story | RF/RN |
|---|-------|-------|
| N.1 | {{STORY_N_1}} | {{STORY_N_1_REF}} |
| N.2 | {{STORY_N_2}} | {{STORY_N_2_REF}} |

> [!NOTE]
> {{SPRINT_N_NOTE}}

### Critérios de Aceite
- {{ACCEPTANCE_CRITERION_1}}
- {{ACCEPTANCE_CRITERION_2}}

---

## 📊 Mapeamento Completo — Atividades × Sprint

| Atividade Priorizada | Sprint |
|----------------------|--------|
| **{{ACTIVITY_1_TITLE}}** | **Sprint {{SPRINT_NUM}}** |
| **{{ACTIVITY_2_TITLE}}** | **Sprint {{SPRINT_NUM}}** |
| **{{ACTIVITY_3_TITLE}}** | **Sprint {{SPRINT_NUM}}** *(parcial)* + **Sprint {{SPRINT_NEXT_NUM}}** *(continuação)* |

---

## 📊 Matriz de Rastreabilidade — Sprint × Requisito

| Requisito | S1 | S2 | S3 | S4 | S5 | SN |
|-----------|:--:|:--:|:--:|:--:|:--:|:--:|
| **RF01** {{RF01_TITLE}} | ◐ | | | | | ● |
| **RF02** {{RF02_TITLE}} | | ● | ◐ | | | |
| **RF03** {{RF03_TITLE}} | ◐ | ● | | | | |
| **RF04** {{RF04_TITLE}} | ◐ | ◐ | | ● | | |
| **RN01** {{RN01_TITLE}} | | | ● | | | |
| **RN02** {{RN02_TITLE}} | | | | ● | | |

> ● = Implementação principal · ◐ = Parcial/preparação


## Plano de Verificação (Verification Plan)

### Testes Automatizados
- **Model Specs**: {{MODEL_SPECS_DESCRIPTION}}
- **Controller Specs**: {{CONTROLLER_SPECS_DESCRIPTION}}
- **Ability Specs**: {{ABILITY_SPECS_DESCRIPTION}}

### Cenários de Testes Manuais
1. **{{MANUAL_TEST_1_TITLE}}**: {{MANUAL_TEST_1_DESCRIPTION}}
2. **{{MANUAL_TEST_2_TITLE}}**: {{MANUAL_TEST_2_DESCRIPTION}}
3. **{{MANUAL_TEST_3_TITLE}}**: {{MANUAL_TEST_3_DESCRIPTION}}
4. **{{MANUAL_TEST_4_TITLE}}**: {{MANUAL_TEST_4_DESCRIPTION}}
