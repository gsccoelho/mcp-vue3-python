"""
templates/molecules/tableMolecule.py
=====================================
Responsabilidade única: receber um ModuleNames e devolver o conteúdo
completo do arquivo <Pascal>TableMolecule.vue como string.

Conteúdo 100% fixo — apenas chamadas a componentes já existentes no
projeto, sem nenhum dado específico do módulo no template/script.
O único ponto variável é o nome do componente exportado (via nome do
arquivo), o conteúdo interno é idêntico para qualquer módulo.

Monta os componentes já existentes no projeto:
  - Box            (@/components/atoms/box/Box.vue)
  - Button         (@/components/atoms/button/Button.vue)
  - DefaultLoader  (@/components/atoms/defaultLoader/DefaultLoader.vue)
  - Paginator      (@/components/atoms/paginator/Paginator.vue)
  - TableDefault   (@/components/molecules/tableDefault/TableDefault.vue)

Contrato de eventos padronizado para todos os módulos:
  - orderBy             → ordenação de coluna
  - click-table-more    → ação de linha (ex.: editar/excluir/ver)
  - add                 → botão "Adicionar"

Não escreve nada em disco — isso é responsabilidade de tools/crud.py.
"""

from __future__ import annotations

from mcp_vue3.utils.path_finder import ModuleNames


def render(names: ModuleNames) -> str:
    """
    Gera o conteúdo do <Pascal>TableMolecule.vue para o módulo informado.

    Exemplo de nome de arquivo final:
        CtreProfissionaisTableMolecule.vue

    `names` é recebido para manter a mesma assinatura dos demais templates
    (consistência da camada 2), mas o conteúdo gerado é fixo — não há
    interpolação de nenhuma variante de nome no corpo do arquivo.
    """
    return """\
<template>
  <div>
    <Box>
      <DefaultLoader :active="loading" />
      <div class="row btn-right">
        <div class="col-md-1">
          <Button title="Adicionar" newStyle="crm-green" @click="$emit('add')" />          
        </div>
      </div>
      <TableDefault
        img="white-eye.svg"
        :dataHeader="dataTable.header"
        :dataBody="dataTable.body"
        :isChecked="dataTable.isChecked"
        :orderBy="dataTable.orderBy"
        :collActions="true"
        @orderBy="$emit('orderBy', $event)"
        @click-table-more="$emit('click-table-more', $event)"
      />
      <Paginator
        class="mt-3"
        :page="cPage"
        :lastPage="cLastPage"
        :perPage="dataTable.perPage"
        :total="cTotal"
        @perPage="dataTable.perPage = $event"
        @goPage="dataTable.newPage = $event"
      />
    </Box>
  </div>
</template>
<script setup>
import Box from '@/components/atoms/box/Box.vue';
import Button from '@/components/atoms/button/Button.vue';
import DefaultLoader from '@/components/atoms/defaultLoader/DefaultLoader.vue';
import Paginator from '@/components/atoms/paginator/Paginator.vue';
import TableDefault from '@/components/molecules/tableDefault/TableDefault.vue';
defineProps({
  cLastPage: { type: Number },
  cPage: { type: Number },
  cTotal: { type: Number },
  dataTable: { type: Object, required: true },
  loading: { type: Boolean, required: true },
});
defineEmits(['orderBy', 'click-table-more', 'add']);
</script>
"""