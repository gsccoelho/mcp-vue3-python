"""
templates/molecules/filtrosMolecule.py
=======================================
Responsabilidade única: receber um ModuleNames e devolver o conteúdo
completo do arquivo <Pascal>FiltrosMolecule.vue como string.

Monta os atoms já existentes no projeto:
  - BaseTitle      (@/components/atoms/title/BaseTitle.vue)
  - Box            (@/components/atoms/box/Box.vue)
  - Button         (@/components/atoms/button/Button.vue)
  - GenericInput   (@/components/atoms/genericInput/GenericInput.vue)

Contrato de eventos padronizado para todos os módulos:
  - searchFilter   → emitido no submit, leva { advanced_search: form }
  - clear          → emitido ao clicar em "Limpar"

Campos do filtro são fixos (campo_1, campo_2) — template genérico de partida,
a ser ajustado manualmente conforme os campos reais do módulo.

Não escreve nada em disco — isso é responsabilidade de tools/crud.py.
"""

from __future__ import annotations

from mcp_vue3.utils.path_finder import ModuleNames


def render(names: ModuleNames) -> str:
    """
    Gera o conteúdo do <Pascal>FiltrosMolecule.vue para o módulo informado.

    Exemplo de nome de arquivo final:
        CtreProfissionaisFiltrosMolecule.vue
    """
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
<script setup>
import BaseTitle from '@/components/atoms/title/BaseTitle.vue';
import Box from '@/components/atoms/box/Box.vue';
import Button from '@/components/atoms/button/Button.vue';
import GenericInput from '@/components/atoms/genericInput/GenericInput.vue';
defineProps({{
  form: {{ type: Object, required: true }},
  sci: {{ type: Number, required: true }},
}});
defineEmits(['searchFilter', 'clear']);
</script>
"""