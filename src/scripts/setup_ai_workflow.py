#!/usr/bin/env python3
import os
import sys

# Adiciona o diretório do script e o diretório de adapters ao path
script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(script_dir)

from adapters.opencode import OpenCodeAdapter
from adapters.antigravity import AntigravityAdapter
from adapters.claude_code import ClaudeCodeAdapter
from utils import update_gitignore

def main():
    print("--- AI Workflow Setup ---")
    
    # 1. Identificação do Ambiente
    print("\nQual ferramenta você deseja configurar?")
    print("1. OpenCode")
    print("2. Antigravity")
    print("3. Claude Code")
    print("4. Codex (Em breve)")
    
    choice = input("\nEscolha uma opção (1-4): ")
    
    # 2. Path da Documentação
    docs_path = input("Informe o diretório de documentação (padrão: docs/): ") or "docs/"
    if not docs_path.endswith("/"):
        docs_path += "/"

    # 3. Estratégia de Documentação
    print("\nQual a estratégia de geração de documentação?")
    print("1. Ignorar (se existir não criar)")
    print("2. Sobrescrever (se existir, excluir e criar um novo)")
    print("3. Atualizar (se existir, atualizar; senão existir, criar) [Padrão]")
    
    doc_choice = input("\nEscolha uma opção (1-3) [3]: ") or "3"
    doc_strategies = {
        "1": "Ignorar (se existir não criar)",
        "2": "Sobrescrever (se existir, excluir e criar um novo)",
        "3": "Atualizar (se existir, atualizar; senão existir, criar)"
    }
    doc_strategy = doc_strategies.get(doc_choice, doc_strategies["3"])

    # 4. SUGGESTION_LEVEL
    print("\nQual o nível de atendimento de sugestões (SUGGESTION_LEVEL)?")
    print("1. Apenas Blockers [Padrão]")
    print("2. Blockers + Sugestões + Qualidade")
    suggestion_level = input("\nEscolha (1-2) [1]: ") or "1"
    while suggestion_level not in ("1", "2"):
        suggestion_level = input("Opção inválida. Escolha 1 ou 2 [1]: ") or "1"

    # 5. BUG_LEVEL
    print("\nQual o nível de correção de bugs (BUG_LEVEL)?")
    print("1. Apenas Críticos/Altos [Padrão]")
    print("2. Críticos/Altos/Médio/Baixo")
    bug_level = input("\nEscolha (1-2) [1]: ") or "1"
    while bug_level not in ("1", "2"):
        bug_level = input("Opção inválida. Escolha 1 ou 2 [1]: ") or "1"

    # Resolvendo caminhos
    # script_dir é src/scripts
    # ai_workflow_path (root do repo) é o pai do pai de script_dir
    ai_workflow_path = os.path.abspath(os.path.join(script_dir, "..", ".."))
    workspace_root = os.path.abspath(os.path.join(ai_workflow_path, ".."))
    
    adapter = None
    if choice == "1":
        adapter = OpenCodeAdapter(workspace_root, ai_workflow_path, docs_path)
    elif choice == "2":
        adapter = AntigravityAdapter(workspace_root, ai_workflow_path, docs_path)
    elif choice == "3":
        adapter = ClaudeCodeAdapter(workspace_root, ai_workflow_path, docs_path)
    else:
        print("Opção inválida ou ainda não implementada.")
        sys.exit(1)
        
    # 4. Execução do Adapter
    print(f"\nConfigurando para {adapter.__class__.__name__}...")
    adapter.setup()
    
    # 5. Atualização do AGENTS.md
    setup_agents_md(workspace_root, ai_workflow_path, docs_path, doc_strategy, suggestion_level, bug_level)
    
    # 6. Atualização do .gitignore
    ignored_paths = adapter.get_ignored_paths()
    # Adiciona a própria pasta do workflow (ex: .agents ou .ai-workflow)
    workflow_dirname = os.path.basename(ai_workflow_path)
    ignored_paths.append(f"{workflow_dirname}/")
    
    update_gitignore(workspace_root, ignored_paths)
    
    print("\n✅ Configuração concluída com sucesso!")

def setup_agents_md(workspace_root, ai_workflow_path, docs_path, doc_strategy, suggestion_level="1", bug_level="1"):
    # O template agora está em src/templates/AGENTS.md
    template_path = os.path.join(ai_workflow_path, "src", "templates", "AGENTS.md")
    target_path = os.path.join(workspace_root, "AGENTS.md")
    
    if not os.path.exists(template_path):
        print(f"⚠️ Template AGENTS.md não encontrado em {template_path}")
        return

    with open(template_path, "r") as f:
        content = f.read()
    
    # Substitui os placeholders
    content = content.replace("[DOCS_PATH]", docs_path)
    content = content.replace("[DOC_STRATEGY]", doc_strategy)

    suggestion_level_desc = "Apenas Blockers" if suggestion_level == "1" else "Blockers + Sugestões + Qualidade"
    bug_level_desc = "Apenas Críticos/Altos" if bug_level == "1" else "Críticos/Altos/Médio/Baixo"

    content = content.replace("[SUGGESTION_LEVEL]", suggestion_level)
    content = content.replace("[SUGGESTION_LEVEL_DESC]", suggestion_level_desc)
    content = content.replace("[BUG_LEVEL]", bug_level)
    content = content.replace("[BUG_LEVEL_DESC]", bug_level_desc)
    
    with open(target_path, "w") as f:
        f.write(content)
    print(f"📄 AGENTS.md gerado em {target_path}")

if __name__ == "__main__":
    main()
