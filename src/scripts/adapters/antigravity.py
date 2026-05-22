import os
from .base_adapter import BaseAdapter
from utils import create_symlink

class AntigravityAdapter(BaseAdapter):
    def setup(self):
        # 1. Garantir que o diretório padrão das customizações é o .agents
        agent_dir = os.path.join(self.workspace_root, ".agents")
        if not os.path.exists(agent_dir):
            os.makedirs(agent_dir)
            print(f"Diretório {agent_dir} criado.")

        # 2. Definir caminhos para os subdiretórios: skills e workflows
        skills_path = os.path.join(agent_dir, "skills")
        workflows_path = os.path.join(agent_dir, "workflows")

        # 3. agents deve ser linkado como workflows dentro de .agents
        create_symlink(
            os.path.join(self.ai_workflow_path, "src", "agents"),
            workflows_path
        )
        
        # 4. commands deve ser linkado como skills dentro de .agents
        create_symlink(
            os.path.join(self.ai_workflow_path, "src", "commands"),
            skills_path
        )

        # 4.1. src/skills deve ser linkado como skills do AI Workflow dentro de .agents/ai-workflow-skills
        ai_workflow_skills_path = os.path.join(agent_dir, "ai-workflow-skills")
        if not os.path.exists(ai_workflow_skills_path):
            os.makedirs(ai_workflow_skills_path)
        source_skills = os.path.join(self.ai_workflow_path, "src", "skills")
        if os.path.exists(source_skills):
            for skill_dir in os.listdir(source_skills):
                skill_source = os.path.join(source_skills, skill_dir)
                if os.path.isdir(skill_source):
                    create_symlink(
                        skill_source,
                        os.path.join(ai_workflow_skills_path, skill_dir)
                    )
        
        # Mapeia a governança e gera o arquivo de contexto projetado (AGENTS.md Seção 13)
        governance_dir = os.path.join(self.workspace_root, self.docs_path, "governance")

        if not os.path.exists(governance_dir):
            os.makedirs(governance_dir)

        # Garante a existência do _context.md projetado
        context_path = os.path.join(governance_dir, "_context.md")
        if not os.path.exists(context_path):
            with open(context_path, 'w', encoding='utf-8') as f:
                f.write("# _context.md — governance\n")
                f.write("> Gerado via: AntigravityAdapter | Fonte: .ai-workflow/src/templates/governance/ | Palavras: ~100\n")
                f.write("> Atualizar quando: Mudança em protocolos ou ADRs\n\n")
                f.write("## O que esta pasta contém\n")
                f.write("Diretrizes de desenvolvimento, protocolos de entrega e registros de decisões arquiteturais projetados da memória interna do AI Workflow.\n")
            print(f"Arquivo de contexto de governança projetado em {context_path}")

    def get_ignored_paths(self):
        # Agora todas as customizações estão centralizadas em .agent/
        return [".agents/"]
