"""
templates_vue2/organisms/organism.py
=======================================
"""

from __future__ import annotations
from mcp_vue3.utils.path_finder import ModuleNames

def render(names: ModuleNames) -> str:
    pascal = names.pascal
    camel = names.camel

    return f"""\
<template>
  <div>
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
  </div>
</template>

<script>
import {pascal}FiltrosMolecule from '@/components/molecules/{camel}/{pascal}FiltrosMolecule.vue';
import {pascal}TableMolecule from '@/components/molecules/{camel}/{pascal}TableMolecule.vue';

export default {{
  name: '{pascal}Organism',
  components: {{
    {pascal}FiltrosMolecule,
    {pascal}TableMolecule,
  }},
  props: {{
    cLastPage: {{ type: Number }},
    cPage: {{ type: Number }},
    cTotal: {{ type: Number }},
    dataTable: {{ type: Object, required: true }},
    form: {{ type: Object, required: true }},
    loading: {{ type: Boolean, required: true }},
  }},
}};
</script>
"""