
import shutil, os

# Verificar patches nos arquivos gerados
base = "/tmp/test_ai_workflow2"

checks = {
    "AGENTS.md": "preenchido pelo Brainstorm",
    "runtime/opencode-template/.opencode/agent/brainstorm.md": "AGENTS.md Seção 1: ✅ preenchido",
    "docs/governance/agents/brainstorm.md": "Quando preencher o AGENTS.md",
    "runtime/README.md": "Rode /brainstorm",
}

all_ok = True
for path, expected in checks.items():
    full = os.path.join(base, path)
    with open(full) as f:
        content = f.read()
    ok = expected in content
    print(f"{'✓' if ok else '✗'} {path} — '{expected[:50]}'")
    if not ok:
        all_ok = False

print()
if all_ok:
    shutil.copy("/tmp/setup_ai_workflow.py", "/tmp/output/setup_ai_workflow.py")
    print(f"✅ Script final salvo. {os.path.getsize('/tmp/output/setup_ai_workflow.py')/1024:.1f} KB")
else:
    print("❌ Algum patch não aplicado corretamente.")
