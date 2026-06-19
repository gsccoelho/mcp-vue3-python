"""
tools/crud.py
====================
Responsabilidade única: Orquestrar a geração completa de um CRUD Vue 3.
"""

from __future__ import annotations
from pathlib import Path

# Importa as utilidades de caminhos e nomes
from mcp_vue3.utils.path_finder import (
    resolve_names,
    resolve_base_path,
    write_file,
    file_report
)

# Importa os renderizadores da camada Molecule
from mcp_vue3.templates.molecules import (
    filtrosMolecule,
    storeMolecule,
    tableMolecule
)

# Importa os renderizadores da camada Organism
from mcp_vue3.templates.organisms import (
    organism,
    storeOrganism
)

# USAMOS ALIASES (as) AQUI PARA EVITAR O CONFLITO DE NOMES:
from mcp_vue3.templates.views import index as view_index
from mcp_vue3.templates.views import store as view_store
from mcp_vue3.templates.router import index as router_index


def gerar_crud(module_name: str, src_path: str) -> str:
    """
    Gera a estrutura completa de componentes e views para um novo módulo Vue
    e injeta automaticamente as rotas no arquivo src/router/index.js.
    """
    names = resolve_names(module_name)
    pascal = names.pascal

    # 1. Resolve as pastas de destino com base nas raízes do projeto e no src_path recebido
    molecules_dir = resolve_base_path(module_name, src_path, root="molecules")
    organisms_dir = resolve_base_path(module_name, src_path, root="organisms")
    views_dir = resolve_base_path(module_name, src_path, root="views")

    # 2. Mapeia os arquivos usando os novos nomes ajustados (view_index)
    files_to_create = [
        (molecules_dir / f"{pascal}FiltrosMolecule.vue", filtrosMolecule.render(names)),
        (molecules_dir / f"{pascal}StoreMolecule.vue", storeMolecule.render(names)),
        (molecules_dir / f"{pascal}TableMolecule.vue", tableMolecule.render(names)),
        (organisms_dir / f"{pascal}Organism.vue", organism.render(names)),
        (organisms_dir / f"{pascal}StoreOrganism.vue", storeOrganism.render(names)),
        (views_dir / f"{pascal}View.vue", view_index.render(names)),  # <-- Ajustado aqui
        (views_dir / f"{pascal}StoreView.vue", view_store.render(names)),
    ]

    # 3. Cria os arquivos novos física e seguramente no disco
    reports = []
    for path, content in files_to_create:
        created = write_file(path, content)
        reports.append(file_report(path, created))

    # 4. Processa a injeção automática de rotas usando o alias do router (router_index)
    router_file_path = Path(src_path) / "router" / "index.js"
    routes_injected = router_index.inject_routes(router_file_path, names)  # <-- Ajustado aqui
    
    if routes_injected:
        reports.append(f"✅ Rotas Atualizadas: {router_file_path}")
    else:
        reports.append(f"⚠️  Rotas já configuradas ou arquivo não encontrado: {router_file_path}")

    # 5. Consolida e gera o relatório final estruturado para o chat
    header = f"🛠️  Estrutura gerada para o módulo: **{pascal}**\n"
    header += "-" * 50 + "\n"
    
    body = "\n".join(reports)
    
    footer = "\n" + "-" * 50
    footer += "\n🚀 Sucesso! Os componentes e as rotas foram adicionados dinamicamente."

    return header + body + footer