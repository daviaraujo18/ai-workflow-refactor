---
name: project-discovery
description: >
  Skill de descoberta completa para projetos novos. Conduz o dev pelas etapas
  de visão, requisitos, arquitetura, UI/UX e modelo de domínio. Gera toda a
  documentação de inception/ e analysis/. Usada pelo Brainstorm quando o
  projeto ainda não tem documentação.
---

# Project Discovery — Descoberta de Projeto Novo

## Quando usar

- O projeto não possui documentação em `inception/`.
- É a primeira sessão de descoberta do projeto.

## Etapas (confirme cada uma com o dev antes de avançar)

### 1 — Visão → `inception/vision.md` + `AGENTS.md` Seção 1

Pergunte uma de cada vez:
- O que o sistema faz? Para quem? O que muda?
- O que está fora do escopo?
- Quem são os stakeholders e personas?
- Quais os resultados esperados?
- Premissas e restrições?

**Ao concluir:** preencha a Seção 1 do `AGENTS.md` (Sistema, Organização, Stack principal, Repositório de governança).

Confirme: "Preenchi a identidade no AGENTS.md. Posso avançar para os requisitos?"

### 2 — Requisitos → `inception/specification.md` + `inception/requirements.md`

Pergunte uma de cada vez:
- Ações por perfil → RF
- Regras invioláveis → RN
- Requisitos não funcionais (segurança, desempenho, auditabilidade, disponibilidade) → RNF
- Casos de uso → UC
- Critérios de aceite globais

> `requirements.md` é o extrato focado da `specification.md` — gere ambos em sequência.

### 3 — Arquitetura → `inception/architecture.md`

Pergunte uma de cada vez:
- Stack tecnológica e framework principal
- Domínios de negócio e modelos por domínio
- Integrações externas
- Estratégia de dados (banco, consistência, flexibilidade)
- Visão de implantação (containers, CI/CD)
- Segurança e controle de acesso
- Decisões arquiteturais imutáveis
- Qualidades arquiteturais (escalabilidade, manutenibilidade, conformidade)

### 4 — UI/UX → `inception/ui_ux.md`

Pergunte uma de cada vez:
- Identidade visual e semântica (cores de status, badges)
- Padrões de busca e filtragem
- Componentes e layout (tema base, estrutura de páginas, formulários, tabelas)
- Elementos de UI específicos do projeto

### 5 — Modelo de Domínio → `analysis/full_domain_model.md`

Pergunte uma de cada vez:
- Entidades principais e seus relacionamentos
- Dicionário de dados por entidade
- Domínios de negócio e agrupamento de entidades

> Em projetos com codebase existente, o CTO deve ser acionado pelo Orchestrator para análise do código e complemento do modelo de domínio.

### 6 — Validação → `inception/plano_validacao.md`

Pergunte uma de cada vez:
- Fases de validação da documentação
- Critérios de conformidade normativa
- Testes automatizados e verificações manuais necessárias

### 7 — README → `inception/README.md`

Gere o índice da pasta `inception/` com resumos de cada documento e status do projeto.

## Regras

- Uma pergunta de cada vez
- Contradição → sinalize antes de continuar
- Nunca invente requisitos
- Confirme cada etapa antes de avançar para a próxima
- Use os templates de `src/templates/inception/` como base para cada documento
