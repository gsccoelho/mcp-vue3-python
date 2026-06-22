"""
templates_vue2/organisms/storeOrganism.py
============================================
"""

from __future__ import annotations
from mcp_vue3.utils.path_finder import ModuleNames

def render(names: ModuleNames) -> str:
    pascal = names.pascal
    camel = names.camel

    return f"""\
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

<script>
import {pascal}StoreMolecule from '@/components/molecules/{camel}/{pascal}StoreMolecule.vue';

export default {{
  name: '{pascal}StoreOrganism',
  components: {{
    {pascal}StoreMolecule,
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