"""
templates/organism/organism.py
=======================================
Responsabilidade única: receber um ModuleNames e devolver o conteúdo
completo do arquivo <Pascal>Organism.vue como string.

Combina as moléculas já criadas no módulo:
  - <Pascal>FiltrosMolecule.vue
  - <Pascal>TableMolecule.vue

Contrato de eventos e props padronizado para todos os módulos.
Não escreve nada em disco — isso é responsabilidade de tools/crud.py.
"""

from __future__ import annotations

from mcp_vue3.utils.path_finder import ModuleNames


def render(names: ModuleNames) -> str:
    """
    Gera o conteúdo do <Pascal>Organism.vue para o módulo informado.

    Exemplo de nome de arquivo final:
        CtreProfissionaisOrganism.vue
    """
    pascal = names.pascal
    camel = names.camel

    return f"""\\
<template>
  <{pascal}FiltrosMolecule
    :form="form"    
    @clear="$emit('clear')"
    @searchFilter="$emit('searchFilter', $event)"
  />

  <{pascal}TableMolecule
    :dataTable="dataTable"
    :loading="loading"
    :cPage="cPage"
    :cLastPage="cLastPage"
    :cTotal="cTotal"
    @orderBy="$emit('orderBy', $event)"
    @click-table-more="$emit('click-table-more', $event)"
    @add="$emit('add')"
  />
</template>

<script setup>
import {pascal}FiltrosMolecule from '@/components/molecules/{camel}/{pascal}FiltrosMolecule.vue';
import {pascal}TableMolecule from '@/components/molecules/{camel}/{pascal}TableMolecule.vue';

defineProps({{
  cLastPage: {{ type: Number }},
  cPage: {{ type: Number }},
  cTotal: {{ type: Number }},
  dataTable: {{ type: Object, required: true }},
  form: {{ type: Object, required: true }},  
  loading: {{ type: Boolean, required: true }},
}});

defineEmits(['searchFilter', 'clear', 'orderBy', 'click-table-more', 'add']);
</script>
"""