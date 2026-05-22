---
name: feature-discovery
description: >
  Skill de descoberta para features em projetos existentes. Conduz o dev
  pela elicitação de requisitos específicos de uma feature e gera o PRD.
  Usada pelo Brainstorm quando o projeto já tem documentação de inception.
---

# Feature Discovery — Descoberta de Feature

## Quando usar

- O projeto já possui documentação em `inception/`.
- O dev solicitou uma nova feature ou melhoria significativa.

## Pré-requisito

Antes de iniciar, leia `inception/_context.md` e `analysis/_context.md` (via skill **boot-protocol**) para entender o contexto existente e evitar inconsistências com o que já está definido.

## Etapas (confirme cada uma com o dev antes de avançar)

### 1 — Contexto da Feature

Pergunte uma de cada vez:
- Qual problema esta feature resolve?
- Quais usuários são afetados?
- Por que é importante agora?

Valide contra o glossário existente. Se um termo conflitar com `inception/_context.md`, chame a atenção: "Seu glossário define X como Y, mas você parece significar Z — qual é?"

### 2 — Requisitos da Feature

Pergunte uma de cada vez:
- Funcionalidades esperadas → RF (numeração continua a do `specification.md`)
- Regras de negócio envolvidas → RN
- Requisitos não funcionais relevantes → RNF
- Edge cases e fluxos alternativos
- Dependências de outras features ou integrações
- O que está fora do escopo desta feature

### 3 — Critérios de Aceite

Pergunte uma de cada vez:
- Quais são os critérios mínimos para considerar a feature pronta?
- Quais cenários de validação são obrigatórios?

### 4 — Geração do PRD → `inception/features/prd_[ITERACAO]_[TASK]_[slug].md`

Compile tudo no PRD usando o template `src/templates/inception/prd.md`:

```
# PRD — [Feature]
## 1. Visão Geral (Contexto + Objetivos de Negócio)
## 2. Requisitos Funcionais (RF)
## 3. Regras de Negócio (RN)
## 4. Requisitos Não-Funcionais (RNF)
## 5. Casos de Uso / Fluxos (Happy Path + Alternativos)
## 6. Critérios de Aceite
```

### 5 — Atualização da Specification

Se a feature introduz novos RFs, RNs ou UCs que alteram o escopo macro do projeto:
- Atualize `inception/specification.md` e `inception/requirements.md` com os novos itens.
- Sinalize ao dev: "Estes requisitos são novos para o projeto. Atualizei a specification."

> Se a feature não altera o escopo macro (apenas adiciona PRD), pule esta etapa.

## Regras

- Uma pergunta de cada vez
- Contradição com docs existentes → sinalize antes de continuar
- Nunca invente requisitos
- Não redesenhe a arquitetura — se a feature implica mudança arquitetural, pare e escale ao dev
- O PRD deve seguir o padrão de nomenclatura do AGENTS.md Seção 13
