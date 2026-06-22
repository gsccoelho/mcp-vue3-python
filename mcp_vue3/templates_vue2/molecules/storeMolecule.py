"""
templates_vue2/molecules/storeMolecule.py
=====================================
"""

from __future__ import annotations
from mcp_vue3.utils.path_finder import ModuleNames

def render(names: ModuleNames) -> str:
    return f"""\
<template>
  <div>
    <DefaultLoader :active="loading" />
    <BaseTitle variant="title-1">Detalhes do Cadastro</BaseTitle>
    <Box>
      <form @submit.prevent="$emit('save', {{ advanced_search: form }})">
        <div class="form-row row">
          <div class="col-md-4">
            <GenericInput type="text" label="Nome" v-model="form.nome" />
          </div>
          <div class="col-md-4">
            <GenericInput
              type="text"
              label="CPF"
              v-model="form.nr_cpf"
              :vMask="'###.###.###-##'"
              :disabled="form.disabled.nr_cpf"
            />
          </div>
          <div class="col-md-4">
            <GenericInput type="text" label="Email" v-model="form.email" />
          </div>
        </div>

        <div class="hr">
          <hr class="hr-2" />
        </div>
        <div class="row btn-right">
          <div class="col-md-1">
            <Button title="Voltar" newStyle="crm-gray" @click="$emit('back')" />
          </div>
          <div class="col-md-1">
            <Button type="submit" title="Salvar" newStyle="crm-green" />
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
import DefaultLoader from '@/components/atoms/defaultLoader/DefaultLoader.vue';

export default {{
  name: '{names.pascal}StoreMolecule',
  components: {{
    BaseTitle,
    Box,
    Button,
    GenericInput,
    DefaultLoader,
  }},
  props: {{
    form: {{ type: Object, required: true }},
    loading: {{ type: Boolean, required: true }},
  }},
}};
</script>
"""