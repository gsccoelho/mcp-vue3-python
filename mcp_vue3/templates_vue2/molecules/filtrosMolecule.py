"""
templates_vue2/molecules/filtrosMolecule.py
=======================================
"""

from __future__ import annotations
from mcp_vue3.utils.path_finder import ModuleNames

def render(names: ModuleNames) -> str:
    label = names.label

    return f"""\
<template>
  <div>
    <BaseTitle variant="title-1">{label}</BaseTitle>

    <BaseTitle variant="title-7">
      Utilize os filtros abaixo para refinar sua busca
    </BaseTitle>
    <Box title="Filtros">
      <form @submit.prevent="$emit('searchFilter', {{ advanced_search: form }})">
        <div class="form-row row">
          <div class="col-md-4">
            <GenericInput type="text" label="Campo 1" v-model="form.campo_1" />
          </div>
          <div class="col-md-4">
            <GenericInput type="text" label="Campo 2" v-model="form.campo_2" />
          </div>
        </div>
        <div class="hr">
          <hr class="hr-2" />
        </div>
        <div class="row btn-right">
          <div class="col-md-1">
            <Button title="Limpar" newStyle="crm-white" @click="$emit('clear')" />
          </div>
          <div class="col-md-1">
            <Button type="submit" title="Pesquisar" newStyle="crm-green" />
          </div>
        </div>
      </form>
    </Box>
  </div>
</template>

<script>
import BaseTitle from '@/components/atoms/title/BaseTitle.vue';
import Box from '@/components/atoms/box/Box.vue';
import Button from '@/components/atoms/button/Button.vue';
import GenericInput from '@/components/atoms/genericInput/GenericInput.vue';

export default {{
  name: '{names.pascal}FiltrosMolecule',
  components: {{
    BaseTitle,
    Box,
    Button,
    GenericInput,
  }},
  props: {{
    form: {{ type: Object, required: true }},
    sci: {{ type: Number, required: true }},
  }},
}};
</script>
"""