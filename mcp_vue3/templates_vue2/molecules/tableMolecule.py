"""
templates_vue2/molecules/tableMolecule.py
=====================================
"""

from __future__ import annotations
from mcp_vue3.utils.path_finder import ModuleNames

def render(names: ModuleNames) -> str:
    return f"""\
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

<script>
import Box from '@/components/atoms/box/Box.vue';
import Button from '@/components/atoms/button/Button.vue';
import DefaultLoader from '@/components/atoms/defaultLoader/DefaultLoader.vue';
import Paginator from '@/components/atoms/paginator/Paginator.vue';
import TableDefault from '@/components/molecules/tableDefault/TableDefault.vue';

export default {{
  name: '{names.pascal}TableMolecule',
  components: {{
    Box,
    Button,
    DefaultLoader,
    Paginator,
    TableDefault,
  }},
  props: {{
    cLastPage: {{ type: Number }},
    cPage: {{ type: Number }},
    cTotal: {{ type: Number }},
    dataTable: {{ type: Object, required: true }},
    loading: {{ type: Boolean, required: true }},
  }},
}};
</script>
"""