# Modelo de Domínio Completo - Projeto [NOME_DO_PROJETO]

Este documento unifica a modelagem técnica de todas as entidades do sistema, agrupadas por áreas de negócio.

## 1. Diagrama de Entidade-Relacionamento (ERD) - Mermaid

```mermaid
erDiagram
    ENTIDADE_A ||--o{ ENTIDADE_B : relacionamento
    ENTIDADE_B }|--|| ENTIDADE_C : relacionamento
```

---

## 2. Entidades Principais e Dicionário de Dados
Abaixo as entidades distribuídas por domínios de negócio, conforme detalhado no [README.md](./README.md):

### 👤 Domínio: [NOME_DO_DOMINIO]
[Descrição breve do propósito do domínio]
| Entidade | Descrição | Link |
| :--- | :--- | :--- |
| **[NomeEntidade]** | [Breve descrição da responsabilidade] | [Detalhes](./models/[nome_arquivo].md) |

---
**Nota Técnica:** Este modelo foi extraído via engenharia reversa do código-fonte e do esquema do banco de dados.
