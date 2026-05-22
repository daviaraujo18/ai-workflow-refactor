# [Nome do Modelo] / [Class Name]

## 1. Descrição Geral
[Descreva o propósito desta entidade no domínio do negócio]

## 2. Dicionário de Dados
| Campo | Tipo | Descrição | Validações |
| :--- | :--- | :--- | :--- |
| campo_exemplo | string | Finalidade do campo | presence, uniqueness |

## 3. Relacionamentos
* **Pertence a (belongs_to):** [Entidade]
* **Possui (has_many):** [Entidade]

## 4. Regras de Negócio e Callbacks
> [!IMPORTANT]
> Descreva aqui as regras extraídas de `before_save`, `after_commit`, etc.

* **Regra 1:** Ao salvar, o sistema calcula X baseado em Y.
* **Regra 2:** Não é permitido excluir se houver vínculo com Z.

## 5. Diagrama de Estado (Mermaid)
```mermaid
stateDiagram-v2
    [*] --> Initial
    Initial --> Processed
```