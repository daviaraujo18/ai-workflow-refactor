import os
from .base_adapter import BaseAdapter
from utils import create_symlink


class ClaudeCodeAdapter(BaseAdapter):
    def setup(self):
        claude_dir = os.path.join(self.workspace_root, ".claude")
        if not os.path.exists(claude_dir):
            os.makedirs(claude_dir)
            print(f"Diretório {claude_dir} criado.")

        # .claude/agents/ → src/agents (subagentes customizados)
        create_symlink(
            os.path.join(self.ai_workflow_path, "src", "agents"),
            os.path.join(claude_dir, "agents"),
        )

        # .claude/commands/ → src/commands (slash commands customizados)
        create_symlink(
            os.path.join(self.ai_workflow_path, "src", "commands"),
            os.path.join(claude_dir, "commands"),
        )

        # .claude/skills/ → src/skills (skills do AI Workflow)
        create_symlink(
            os.path.join(self.ai_workflow_path, "src", "skills"),
            os.path.join(claude_dir, "skills"),
        )

        # Gera CLAUDE.md no workspace com referência às regras de governança
        self._setup_claude_md()

    def _setup_claude_md(self):
        claude_md_path = os.path.join(self.workspace_root, "CLAUDE.md")
        if os.path.exists(claude_md_path):
            print(f"CLAUDE.md já existe em {claude_md_path}. Pulando criação.")
            return

        rules_rel = os.path.join(
            self.docs_path, "governance", "rules"
        ).rstrip("/")

        tech_rules_rel = os.path.join(
            self.docs_path, "technical", "rules"
        ).rstrip("/")

        content = f"""# CLAUDE.md

## Documentação do Projeto

A documentação estruturada do projeto está em `{self.docs_path}`.

## Regras de Governança

As regras de governança estão em `{rules_rel}/`.

Leia os arquivos deste diretório antes de executar qualquer tarefa para garantir
conformidade com os protocolos estabelecidos.

## Regras Técnicas

As regras técnicas de nomenclatura e idioma estão em `{tech_rules_rel}/`.

Leia estes arquivos antes de gerar qualquer código.
"""
        with open(claude_md_path, "w") as f:
            f.write(content)
        print(f"CLAUDE.md gerado em {claude_md_path}")

        # Cria symlink das regras de governança no diretório de docs do projeto
        project_docs_rules = os.path.join(
            self.workspace_root, self.docs_path, "governance", "rules"
        )
        parent_dir = os.path.dirname(project_docs_rules)
        if not os.path.exists(parent_dir):
            os.makedirs(parent_dir)

        create_symlink(
            os.path.join(self.ai_workflow_path, "src", "rules", "governance"),
            project_docs_rules,
        )

        # Cria symlink das regras técnicas no diretório de docs do projeto
        project_tech_rules = os.path.join(
            self.workspace_root, self.docs_path, "technical", "rules"
        )
        parent_dir_tech = os.path.dirname(project_tech_rules)
        if not os.path.exists(parent_dir_tech):
            os.makedirs(parent_dir_tech)

        create_symlink(
            os.path.join(self.ai_workflow_path, "src", "rules", "technical"),
            project_tech_rules,
        )

    def get_ignored_paths(self):
        return [".claude/"]
