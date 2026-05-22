import os
import json
from .base_adapter import BaseAdapter
from utils import create_symlink

class OpenCodeAdapter(BaseAdapter):
    def setup(self):
        opencode_dir = os.path.join(self.workspace_root, ".opencode")
        if not os.path.exists(opencode_dir):
            os.makedirs(opencode_dir)
            print(f"Diretório {opencode_dir} criado.")

        # Criar opencode.json base se não existir
        opencode_json_path = os.path.join(self.workspace_root, "opencode.json")
        if not os.path.exists(opencode_json_path):
            template_path = os.path.join(self.ai_workflow_path, "src", "templates", "opencode.json")
            if os.path.exists(template_path):
                import shutil
                shutil.copy(template_path, opencode_json_path)
            else:
                base_config = {
                    "$schema": "https://opencode.ai/config.json",
                    "autoupdate": True
                }
                with open(opencode_json_path, 'w') as f:
                    json.dump(base_config, f, indent=4)
            print(f"Arquivo {opencode_json_path} criado com configuração base.")

        # Criar subdirectórios e symlinks
        symlink_mappings = [
            ("agent", os.path.join(self.ai_workflow_path, "src", "agents")),
            ("command", os.path.join(self.ai_workflow_path, "src", "commands")),
            ("skills", os.path.join(self.ai_workflow_path, "src", "skills")),
            ("templates", os.path.join(self.ai_workflow_path, "src", "templates")),
        ]

        for subdir_name, source_path in symlink_mappings:
            target_path = os.path.join(opencode_dir, subdir_name)
            if not os.path.exists(target_path) and not os.path.islink(target_path):
                create_symlink(source_path, target_path)

        # Mapeia a governança e gera o arquivo de contexto projetado (AGENTS.md Seção 13)
        governance_dir = os.path.join(self.workspace_root, self.docs_path, "governance")

        if not os.path.exists(governance_dir):
            os.makedirs(governance_dir)

        # Garante a existência do _context.md projetado
        context_path = os.path.join(governance_dir, "_context.md")
        if not os.path.exists(context_path):
            with open(context_path, 'w', encoding='utf-8') as f:
                f.write("# _context.md — governance\n")
                f.write("> Gerado via: OpenCodeAdapter | Fonte: .ai-workflow/src/templates/governance/ | Palavras: ~100\n")
                f.write("> Atualizar quando: Mudança em protocolos ou ADRs\n\n")
                f.write("## O que esta pasta contém\n")
                f.write("Diretrizes de desenvolvimento, protocolos de entrega e registros de decisões arquiteturais projetados da memória interna do AI Workflow.\n")
            print(f"Arquivo de contexto de governança projetado em {context_path}")

    def get_ignored_paths(self):
        return [".opencode/"]
