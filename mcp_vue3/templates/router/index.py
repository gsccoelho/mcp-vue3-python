"""
templates/router/index.py
=======================================
Responsabilidade única: Analisar o arquivo router/index.js linha por linha,
descobrir o maior 'order' atual, injetar os imports no topo e anexar as
novas rotas exatamente no final do array de filhos (children) do MainLayout.
"""

from __future__ import annotations
import re
from pathlib import Path
from mcp_vue3.utils.path_finder import ModuleNames


def inject_routes(router_file_path: Path, names: ModuleNames) -> bool:
    """
    Lê o router/index.js, descobre o maior 'order', injeta imports no topo
    e localiza o fechamento exato do array children do MainLayout para inserir
    as novas rotas com fechamentos perfeitos de chaves e colchetes.
    """
    if not router_file_path.exists():
        return False

    content = router_file_path.read_text(encoding="utf-8")

    pascal = names.pascal
    route_base = names.route_base
    id_field = names.id_field
    label = names.label

    # 1. Idempotência: Se a rota já existe, ignora
    if f"name: '{route_base}'" in content:
        return False

    # 2. Descobrir e incrementar o 'order' automaticamente
    orders = [int(x) for x in re.findall(r"order:\s*(\d+)", content)]
    next_order = max(orders) + 1 if orders else 1

    # Split por linhas para manipulação controlada
    lines = content.splitlines()

    # 3. Injetar imports no topo (logo após o último import existente)
    new_imports = [
        f"import {pascal}View from '@/views/{names.camel}/{pascal}View.vue';",
        f"import {pascal}StoreView from '@/views/{names.camel}/{pascal}StoreView.vue';"
    ]
    
    last_import_idx = 0
    for idx, line in enumerate(lines):
        if line.strip().startswith("import "):
            last_import_idx = idx
            
    lines[last_import_idx+1:last_import_idx+1] = new_imports

    # 4. Criar o bloco de rotas perfeitamente formatado
    # Sem duplicar chaves na abertura e FECHANDO a última chave corretamente no final!
    new_routes_block = [
        f"        {{",
        f"          path: '/{route_base}/',",
        f"          name: '{route_base}',",
        f"          component: {pascal}View,",
        f"          meta: {{",
        f"            isVisible: true,",
        f"            title: '{label}',",
        f"            roles: ['sci-ctre-admin', 'ctre-pj-master'],",
        f"            requiresAuth: true,",
        f"            order: {next_order},",
        f"          }},",
        f"        }},",
        f"        {{",
        f"          path: '/{route_base}',",
        f"          name: '{route_base}-add',",
        f"          component: {pascal}StoreView,",
        f"          meta: {{",
        f"            isVisible: false,",
        f"            title: '{label} Detalhes',",
        f"            roles: ['sci-ctre-admin', 'ctre-pj-master'],",
        f"            requiresAuth: true,",
        f"            order: {next_order},",
        f"          }},",
        f"        }},",
        f"        {{",
        f"          path: '/{route_base}/:{id_field}',",
        f"          name: '{route_base}-detail',",
        f"          component: {pascal}StoreView,",
        f"          meta: {{",
        f"            isVisible: false,",
        f"            title: '{label} Detalhes',",
        f"            roles: ['sci-ctre-admin', 'ctre-pj-master'],",
        f"            requiresAuth: true,",
        f"            order: {next_order},",
        f"          }},",
        f"        }}," # <-- ISSO CORRIGE O SEU ERRO! Fecha a última rota do bloco com vírgula para permitir futuras expansões
    ]

    # 5. Localizar o fechamento do array 'children' do MainLayout
    inside_main_layout = False
    inside_children = False
    target_line_idx = -1

    for idx, line in enumerate(lines):
        if "component: MainLayout" in line:
            inside_main_layout = True
        if inside_main_layout and "children: [" in line:
            inside_children = True
            continue
        
        # Localiza a linha exata de fechamento do array 'children'
        if inside_children and line.strip() == "]," and ("      ]," in line or "        ]," in line):
            target_line_idx = idx
            break

    # Se encontramos a linha de fechamento, injetamos as novas rotas logo antes dela
    if target_line_idx != -1:
        lines[target_line_idx:target_line_idx] = new_routes_block
        
        # Salva o arquivo remontado
        router_file_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return True

    return False