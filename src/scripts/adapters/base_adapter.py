from abc import ABC, abstractmethod

class BaseAdapter(ABC):
    def __init__(self, workspace_root, ai_workflow_path, docs_path):
        self.workspace_root = workspace_root
        self.ai_workflow_path = ai_workflow_path
        self.docs_path = docs_path

    @abstractmethod
    def setup(self):
        """Executa a configuração específica da ferramenta."""
        pass

    @abstractmethod
    def get_ignored_paths(self):
        """Retorna a lista de caminhos a serem ignorados no .gitignore."""
        pass
