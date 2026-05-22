
# ─────────────────────────────────────────────
# PATCH 5: brainstorm.md (opencode) — atualizar entrega final para incluir AGENTS.md
# ─────────────────────────────────────────────
old_brainstorm_entrega = """## Entrega
```
✅ Brainstorm concluído.
Documentos: [lista]
Decisões: [lista]
Lacunas: [lista ou nenhuma]
➡️ Próxima Ação: Summarizer — Pastas: [lista]
```"""

new_brainstorm_entrega = """## Entrega
```
✅ Brainstorm concluído.
AGENTS.md Seção 1: ✅ preenchido
Documentos: [lista]
Decisões: [lista]
Lacunas: [lista ou nenhuma]
➡️ Próxima Ação: Summarizer — Pastas: [lista]
```"""

script = script.replace(old_brainstorm_entrega, new_brainstorm_entrega, 1)
assert new_brainstorm_entrega in script, "PATCH 5 falhou"
print("✓ PATCH 5: entrega do brainstorm opencode atualizada")

# ─────────────────────────────────────────────
# PATCH 6: runtime/README.md — remover passo manual de editar AGENTS.md
# ─────────────────────────────────────────────
old_readme = """2. Edite o `AGENTS.md`:
   - Preencha `[NOME DO SISTEMA]`, `[ORGANIZAÇÃO]`, `[STACK]`
   - Ajuste o caminho para `ai-workflow/docs/`

3. Configure o provider em `.opencode/opencode.json`:"""

new_readme = """2. Configure o provider em `.opencode/opencode.json`:"""

script = script.replace(old_readme, new_readme, 1)
assert new_readme in script, "PATCH 6 falhou"
print("✓ PATCH 6: README.md atualizado — passo manual removido")

# ─────────────────────────────────────────────
# PATCH 7: runtime/README.md — atualizar próximos passos do sumário no script
# ─────────────────────────────────────────────
old_proximos = """  print("  Próximos passos:")
  print("  1. Edite AGENTS.md: preencha [NOME], [STACK], caminho do ai-workflow")
  print("  2. Configure .opencode/opencode.json com sua API key")
  print("  3. Rode: /orchestrator")"""

new_proximos = """  print("  Próximos passos:")
  print("  1. Configure .opencode/opencode.json com sua API key")
  print("  2. Rode /brainstorm — ele preencherá o AGENTS.md automaticamente")
  print("  3. Siga o pipeline: /summarize → /project-plan → /sprint-plan → /implement")"""

script = script.replace(old_proximos, new_proximos, 1)
assert new_proximos in script, "PATCH 7 falhou"
print("✓ PATCH 7: sumário final do script atualizado")
