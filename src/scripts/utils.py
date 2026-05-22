import os

def update_gitignore(workspace_root, paths_to_ignore):
    gitignore_path = os.path.join(workspace_root, ".gitignore")
    marker_start = "# --- AI Workflow Auto-Generated ---"
    marker_end = "# ----------------------------------"
    
    content = ""
    if os.path.exists(gitignore_path):
        with open(gitignore_path, "r") as f:
            content = f.read()

    new_section = f"{marker_start}\n"
    
    # Itens obrigatórios de governança (AGENTS.md)
    global_ignores = [".agents/", "opencode.json"]
    for item in global_ignores:
        if item not in paths_to_ignore:
            new_section += f"{item}\n"

    for path in paths_to_ignore:
        new_section += f"{path}\n"
    new_section += marker_end

    if marker_start in content:
        import re
        pattern = re.escape(marker_start) + r".*?" + re.escape(marker_end)
        if re.search(pattern, content, re.DOTALL):
            new_content = re.sub(pattern, new_section, content, flags=re.DOTALL)
        else:
            # Fallback if end marker is missing
            new_content = content + "\n" + new_section
    else:
        if content and not content.endswith("\n"):
            content += "\n"
        new_content = content + "\n" + new_section
    
    with open(gitignore_path, "w") as f:
        f.write(new_content)
    print(f".gitignore atualizado com: {paths_to_ignore}")

def create_symlink(source, target):
    """
    Cria um link simbólico. Se falhar (ex: SO sem suporte), tenta copiar (não implementado aqui por brevidade, mas recomendado).
    """
    if os.path.islink(target) or os.path.exists(target):
        print(f"Alvo {target} já existe. Removendo para recriar link.")
        if os.path.isdir(target) and not os.path.islink(target):
            import shutil
            shutil.rmtree(target)
        else:
            os.remove(target)
            
    os.symlink(source, target)
    print(f"Link criado: {target} -> {source}")
