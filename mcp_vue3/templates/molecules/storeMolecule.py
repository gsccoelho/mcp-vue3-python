"""
templates/molecules/storeMolecule.py
=====================================
Responsabilidade única: receber um ModuleNames e devolver o conteúdo
completo do arquivo <Pascal>StoreMolecule.vue como string.

Conteúdo 100% fixo — apenas chamadas a componentes já existentes no
projeto, sem nenhum dado específico do módulo no template/script.
Campos (nome, nr_cpf, email) e título ("Detalhes do Cadastro") são
fixos como template padrão para todos os módulos.

Monta os componentes já existentes no projeto:
  - BaseTitle      (@/components/atoms/title/BaseTitle.vue)
  - Box            (@/components/atoms/box/Box.vue)
  - Button         (@/components/atoms/button/Button.vue)
  - GenericInput   (@/components/atoms/genericInput/GenericInput.vue)
  - DefaultLoader  (@/components/atoms/defaultLoader/DefaultLoader.vue)

Contrato de eventos padronizado para todos os módulos:
  - back   → botão "Voltar"
  - save   → submit do formulário, leva { advanced_search: form }

Não escreve nada em disco — isso é responsabilidade de tools/crud.py.
"""

from __future__ import annotations

from mcp_vue3.utils.path_finder import ModuleNames


def render(names: ModuleNames) -> str:
    """
    Gera o conteúdo do <Pascal>StoreMolecule.vue para o módulo informado.

    Exemplo de nome de arquivo final:
        CtreProfissionaisStoreMolecule.vue

    `names` é recebido para manter a mesma assinatura dos demais templates
    (consistência da camada 2), mas o conteúdo gerado é fixo — não há
    interpolação de nenhuma variante de nome no corpo do arquivo.
    """
    return """\
<template>
  <div>
    <DefaultLoader :active="loading" />
    <BaseTitle variant="title-1">Detalhes do Cadastro</BaseTitle>
    <Box>
      <form @submit.prevent="$emit('save', { advanced_search: form })">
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
<script setup>
import BaseTitle from '@/components/atoms/title/BaseTitle.vue';
import Box from '@/components/atoms/box/Box.vue';
import Button from '@/components/atoms/button/Button.vue';
import GenericInput from '@/components/atoms/genericInput/GenericInput.vue';
import DefaultLoader from '@/components/atoms/defaultLoader/DefaultLoader.vue';
defineProps({
  form: { type: Object, required: true },
  loading: { type: Boolean, required: true },  
});
defineEmits(['back', 'save']);
</script>
"""