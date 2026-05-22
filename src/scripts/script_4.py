
old_proximos = '''print("  Próximos passos:")
print("  1. Edite AGENTS.md: preencha [NOME], [STACK], caminho do ai-workflow")
print("  2. Configure .opencode/opencode.json com sua API key")
print("  3. Rode: /orchestrator")'''

new_proximos = '''print("  Próximos passos:")
print("  1. Configure .opencode/opencode.json com sua API key")
print("  2. Rode /brainstorm — ele preencherá o AGENTS.md automaticamente")
print("  3. Siga o pipeline: /summarize -> /project-plan -> /sprint-plan -> /implement")'''

script = script.replace(old_proximos, new_proximos, 1)
assert new_proximos in script, "PATCH 7 falhou"
print("✓ PATCH 7: sumário final do script atualizado")

# ─────────────────────────────────────────────
# Salvar e testar
# ─────────────────────────────────────────────
with open("/tmp/setup_ai_workflow.py", "w", encoding="utf-8") as f:
    f.write(script)

import subprocess, shutil, os

# Limpar teste anterior
shutil.rmtree("/tmp/test_ai_workflow2", ignore_errors=True)

result = subprocess.run(
    ["python3", "/tmp/setup_ai_workflow.py", "/tmp/test_ai_workflow2"],
    capture_output=True, text=True
)
print(result.stdout[-1200:])
if result.stderr:
    print("STDERR:", result.stderr[:300])
