"""
templates/organism/storeOrganism.py
============================================
Responsabilidade única: receber um ModuleNames e devolver o conteúdo
completo do arquivo <Pascal>StoreOrganism.vue como string.

Encapsula a molécula de formulário de cadastro do módulo:
  - <Pascal>StoreMolecule.vue

Contrato de eventos e props padronizado para todos os módulos.
Não escreve nada em disco — isso é responsabilidade de tools/crud.py.
"""

from __future__ import annotations

from mcp_vue3.utils.path_finder import ModuleNames


def render(names: ModuleNames) -> str:
    """
    Gera o conteúdo do <Pascal>StoreOrganism.vue para o módulo informado.

    Exemplo de nome de arquivo final:
        CtreProfissionaisStoreOrganism.vue
    """
    pascal = names.pascal
    camel = names.camel

    return f"""\\
<template>
  <{pascal}StoreMolecule
    :form="form"
    :dataTable="dataTable"
    :loading="loading"
    :cPage="cPage"
    :cLastPage="cLastPage"
    :cTotal="cTotal"    
    @save="$emit('save', $event)"
    @back="$emit('back')"
    @click-table-more="$emit('click-table-more', $event)"
  />
</template>

<script setup>
import {pascal}StoreMolecule from '@/components/molecules/{camel}/{pascal}StoreMolecule.vue';

defineProps({{
  cLastPage: {{ type: Number }},
  cPage: {{ type: Number }},
  cTotal: {{ type: Number }},
  dataTable: {{ type: Object, required: true }},
  form: {{ type: Object, required: true }},  
  loading: {{ type: Boolean, required: true }},  
}});

defineEmits(['orderBy', 'click-table-more', 'back', 'save']);
</script>
"""