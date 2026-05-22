# UI/UX PRINCIPLES — {{PROJECT_NAME}}

Este documento define os padrões visuais e de experiência do usuário para o sistema {{PROJECT_NAME}}, garantindo consistência em todas as interfaces.

---

## 🎨 Identidade Visual e Semântica

Para manter a clareza e a previsibilidade para o usuário, seguimos regras semânticas rígidas para o uso de cores em elementos de status e feedback.

### Cores de Status (Badges)

Sempre que um valor afirmativo ou negativo for exibido (ex: {{STATUS_EXAMPLES}}), as cores devem seguir a lógica semântica padrão do sistema:

- **{{POSITIVE_LABEL}}**: Sempre utilizar {{POSITIVE_COLOR_CLASS}} ({{POSITIVE_COLOR_NAME}}).
- **{{NEGATIVE_LABEL}}**: Sempre utilizar {{NEGATIVE_COLOR_CLASS}} ({{NEGATIVE_COLOR_NAME}}).

> [!IMPORTANT]
> **Decisão Técnica ({{DECISION_DATE}})**: {{UI_UX_DECISION_DESCRIPTION}}

---

## 🔍 Busca e Filtragem

Para garantir uma experiência de pesquisa consistente em todas as telas de listagem (`index`), os formulários de busca devem seguir o padrão:

1. **Campo de Busca Principal (`main_field`)**: {{MAIN_SEARCH_FIELD_DESCRIPTION}}
2. **Filtros Avançados (`search_fields`)**: 
   - {{ADVANCED_FILTERS_ORDER_RULE}}
   - {{ADVANCED_FILTERS_SPECIFIC_FIELDS}}
3. **Mapeamento de Enums**: {{ENUM_FILTER_MAPPING_RULE}}

---

## 🏗️ Componentes e Layout

- **Tema Base**: {{UI_THEME_BASE}}
- **Estrutura de Páginas**: {{PAGE_STRUCTURE_DESCRIPTION}}
- **Formulários**: {{FORM_LAYOUT_STANDARDS}}
- **Tabelas**: {{TABLE_LISTING_STANDARDS}}

---

## 📊 Elementos de UI

| Elemento | Padrão | Uso |
| :--- | :--- | :--- |
| **{{UI_ELEMENT_1_NAME}}** | {{UI_ELEMENT_1_PATTERN}} | {{UI_ELEMENT_1_USAGE}} |
| **{{UI_ELEMENT_2_NAME}}** | {{UI_ELEMENT_2_PATTERN}} | {{UI_ELEMENT_2_USAGE}} |
| **{{UI_ELEMENT_3_NAME}}** | {{UI_ELEMENT_3_PATTERN}} | {{UI_ELEMENT_3_USAGE}} |
