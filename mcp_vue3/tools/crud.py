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

# --- IMPORTACOES DO VUE 2 ---
from mcp_vue3.templates_vue2.molecules import (
    filtrosMolecule as filtrosMolecule_vue2,
    storeMolecule as storeMolecule_vue2,
    tableMolecule as tableMolecule_vue2
)
from mcp_vue3.templates_vue2.organisms import (
    organism as organism_vue2,
    storeOrganism as storeOrganism_vue2
)
from mcp_vue3.templates_vue2.views import index as view_index_vue2
from mcp_vue3.templates_vue2.views import store as view_store_vue2
from mcp_vue3.templates_vue2.router import index as router_index_vue2
from mcp_vue3.templates_vue2.services import service_js as service_js_vue2


def gerar_crud_vue2(module_name: str, src_path: str) -> str:
    """
    Gera a estrutura completa de componentes e views para um novo módulo Vue 2 (Options API)
    e injeta automaticamente as rotas no arquivo src/router/index.js.
    """
    names = resolve_names(module_name)
    pascal = names.pascal

    # 1. Resolve as pastas de destino com base nas raízes do projeto e no src_path recebido
    molecules_dir = resolve_base_path(module_name, src_path, root="molecules")
    organisms_dir = resolve_base_path(module_name, src_path, root="organisms")
    views_dir = resolve_base_path(module_name, src_path, root="views")
    services_dir = views_dir / "services"

    # 2. Mapeia os arquivos usando os novos nomes ajustados do vue2
    files_to_create = [
        (molecules_dir / f"{pascal}FiltrosMolecule.vue", filtrosMolecule_vue2.render(names)),
        (molecules_dir / f"{pascal}StoreMolecule.vue", storeMolecule_vue2.render(names)),
        (molecules_dir / f"{pascal}TableMolecule.vue", tableMolecule_vue2.render(names)),
        (organisms_dir / f"{pascal}Organism.vue", organism_vue2.render(names)),
        (organisms_dir / f"{pascal}StoreOrganism.vue", storeOrganism_vue2.render(names)),
        (views_dir / f"{pascal}View.vue", view_index_vue2.render(names)),
        (views_dir / f"{pascal}StoreView.vue", view_store_vue2.render(names)),
        (services_dir / f"{names.camel}Service.js", service_js_vue2.render(names)),
    ]

    # 3. Cria os arquivos novos física e seguramente no disco
    reports = []
    for path, content in files_to_create:
        created = write_file(path, content)
        reports.append(file_report(path, created))

    # 4. Processa a injeção automática de rotas usando o alias do router
    router_file_path = Path(src_path) / "router" / "index.js"
    routes_injected = router_index_vue2.inject_routes(router_file_path, names)

    if routes_injected:
        reports.append(f"✅ Rotas Atualizadas: {router_file_path}")
    else:
        reports.append(f"⚠️  Rotas já configuradas ou arquivo não encontrado: {router_file_path}")

    # 5. Consolida e gera o relatório final estruturado para o chat
    header = f"🛠️  Estrutura Vue 2 gerada para o módulo: **{pascal}**\n"
    header += "-" * 50 + "\n"

    body = "\n".join(reports)

    footer = "\n" + "-" * 50
    footer += "\n🚀 Sucesso! Os componentes Vue 2 (Options API) e as rotas foram adicionados dinamicamente."

    return header + body + footer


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
    services_dir = views_dir / "services"

    # 2. Mapeia os arquivos usando os novos nomes ajustados (view_index)
    files_to_create = [
        (molecules_dir / f"{pascal}FiltrosMolecule.vue", filtrosMolecule.render(names)),
        (molecules_dir / f"{pascal}StoreMolecule.vue", storeMolecule.render(names)),
        (molecules_dir / f"{pascal}TableMolecule.vue", tableMolecule.render(names)),
        (organisms_dir / f"{pascal}Organism.vue", organism.render(names)),
        (organisms_dir / f"{pascal}StoreOrganism.vue", storeOrganism.render(names)),
        (views_dir / f"{pascal}View.vue", view_index.render(names)),  # <-- Ajustado aqui
        (views_dir / f"{pascal}StoreView.vue", view_store.render(names)),
        (services_dir / f"{names.camel}Service.js", service_js_vue2.render(names)),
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