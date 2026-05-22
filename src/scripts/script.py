
# Ler o script atual e fazer os patches cirúrgicos

with open("/tmp/setup_ai_workflow.py", "r", encoding="utf-8") as f:
    script = f.read()

# ─────────────────────────────────────────────
# PATCH 1: AGENTS.md — Seção 1 Identidade do Projeto
# ─────────────────────────────────────────────
old_sec1 = """## 1. Identidade do Projeto

- **Sistema:** [NOME DO SISTEMA]
- **Organização:** [NOME DA ORGANIZAÇÃO]
- **Stack principal:** [ex: Ruby on Rails 8 + Hotwire + AdminLTE 4 + Sidekiq/Redis]
- **Repositório de governança:** `../orchestrator/docs/` (ou URL do repositório)
- **Sprint atual:** ver `ai-workflow/docs/progress/_context.md`"""

new_sec1 = """## 1. Identidade do Projeto

> ⚙️ **Esta seção é preenchida pelo agente Brainstorm** ao final da Etapa 1 (Visão).
> Não edite manualmente — os dados vêm da sessão de descoberta.

- **Sistema:** [preenchido pelo Brainstorm]
- **Organização:** [preenchido pelo Brainstorm]
- **Stack principal:** [preenchido pelo Brainstorm]
- **Repositório de governança:** [preenchido pelo Brainstorm]
- **Sprint atual:** ver `ai-workflow/docs/progress/_context.md`"""

script = script.replace(old_sec1, new_sec1, 1)
assert new_sec1 in script, "PATCH 1 falhou"
print("✓ PATCH 1: AGENTS.md Seção 1 atualizada")

# ─────────────────────────────────────────────
# PATCH 2: AGENTS.md — Seção 8 Protocolo de Boot (remover passo de editar AGENTS.md)
# sem mudança necessária lá, mas verificar seção 2 "quando _context.md não existem"
# ─────────────────────────────────────────────
# Nada a mudar na seção 2 — já está correto.
print("✓ PATCH 2: sem mudança necessária nas outras seções do AGENTS.md")
