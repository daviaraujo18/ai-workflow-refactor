
# ─────────────────────────────────────────────
# PATCH 3: brainstorm.md (governance) — adicionar responsabilidade de preencher AGENTS.md
# ─────────────────────────────────────────────
old_brainstorm_gov = """## Insumos
- Projeto novo: nenhum pré-requisito
- Feature existente: `inception/_context.md` + `progress/_context.md`

## Entregáveis
- Projeto novo: `inception/vision.md`, `specification.md`, `architecture.md`,
  esboço de `analysis/full_domain_model.md`
- Feature: `docs/prompts/brainstorm/feature_[nome].md`
- Sempre: sumário de handoff com pastas para o Summarizer processar"""

new_brainstorm_gov = """## Insumos
- Projeto novo: nenhum pré-requisito
- Feature existente: `inception/_context.md` + `progress/_context.md`

## Entregáveis
- Projeto novo: `inception/vision.md`, `specification.md`, `architecture.md`,
  esboço de `analysis/full_domain_model.md`
- Feature: `docs/prompts/brainstorm/feature_[nome].md`
- **Sempre:** atualização da Seção 1 do `AGENTS.md` (Sistema, Organização, Stack, caminho do ai-workflow)
- **Sempre:** sumário de handoff com pastas para o Summarizer processar

## Quando preencher o AGENTS.md
Ao final da **Etapa 1 (Visão)**, o Brainstorm já tem todos os dados necessários.
Antes de avançar para a Etapa 2, preencher a Seção 1 do `AGENTS.md` e confirmar com o dev:
- "Preenchi a identidade do projeto no AGENTS.md com os dados que você informou. Confirma?"
- Se ok → avançar para Etapa 2."""

script = script.replace(old_brainstorm_gov, new_brainstorm_gov, 1)
assert new_brainstorm_gov in script, "PATCH 3 falhou"
print("✓ PATCH 3: brainstorm.md governance atualizado")

# ─────────────────────────────────────────────
# PATCH 4: brainstorm.md (opencode agent) — adicionar etapa 0 e confirmação AGENTS.md
# ─────────────────────────────────────────────
old_brainstorm_oc_etapas = """## Etapas (confirme cada uma antes de avançar)

### 1 — Visão → `vision.md`
- O que o sistema faz? Para quem? O que muda? O que está fora do escopo?

### 2 — Requisitos → `specification.md`"""

new_brainstorm_oc_etapas = """## Etapas (confirme cada uma antes de avançar)

### 1 — Visão → `vision.md` + `AGENTS.md` Seção 1
- O que o sistema faz? Para quem? O que muda? O que está fora do escopo?
- **Ao concluir esta etapa:** preencha a Seção 1 do `AGENTS.md` com os dados coletados:
  - Sistema, Organização, Stack principal, caminho do repositório ai-workflow
- Confirme com o dev: "Preenchi a identidade no AGENTS.md. Posso avançar para os requisitos?"

### 2 — Requisitos → `specification.md`"""

script = script.replace(old_brainstorm_oc_etapas, new_brainstorm_oc_etapas, 1)
assert new_brainstorm_oc_etapas in script, "PATCH 4 falhou"
print("✓ PATCH 4: brainstorm.md opencode agent atualizado")
