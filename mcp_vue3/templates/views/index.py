"""
templates/views/index.py
=======================================
Responsabilidade única: receber um ModuleNames e devolver o conteúdo
completo do arquivo <Pascal>View.vue como string.

Este é o arquivo principal de listagem (index) da view. Ele:
  - Importa o Organism correspondente da listagem.
  - Importa o Service correspondente para chamadas de API.
  - Define a reatividade do formulário de filtros e do dataTable.
  - Controla ações de paginação, busca e roteamento dinâmico.

Não escreve nada em disco — isso é responsabilidade de tools/crud.py.
"""

from __future__ import annotations

from mcp_vue3.utils.path_finder import ModuleNames


def render(names: ModuleNames) -> str:
    """
    Gera o conteúdo do <Pascal>View.vue para o módulo informado.

    Exemplo de nome de arquivo final:
        CtreProfissionaisView.vue
    """
    pascal = names.pascal          # Ex: CtreProfissionais
    camel = names.camel            # Ex: ctreProfissionais
    route_base = names.route_base  # Ex: ctre-profissionais
    id_field = names.id_field      # Ex: id_ctre_profissionais

    return f"""\
<template>
  <div>
    <Alert ref="alert" />

    <{pascal}Organism
      :dataTable="dataTable"
      :form="form"
      :loading="loading"      
      :cPage="cPage"
      :cLastPage="cLastPage"
      :cTotal="cTotal"      
      @clear="clear"
      @searchFilter="searchFilter"
      @orderBy="table"
      @click-table-more="clickTableMore"      
      @add="add"
    />
  </div>
</template>

<script setup>
import Alert from '@/components/atoms/alert/Alert.vue';
import {pascal}Organism from '@/components/organisms/{camel}/{pascal}Organism.vue';
import {camel}Service from './services/{camel}Service.js';
import {{ ref, reactive, computed, watch, onMounted }} from 'vue';
import {{ useAuthStore }} from '@/stores/auth.js';
import {{ useRouter }} from 'vue-router';

const router = useRouter();

const initialForm = {{
  id: '',
  campo_1: '',
  campo_2: '',
  nr_cpf: '',  
}};
const alert = ref(null);

const initialDataTableHeader = [
  {{ name: 'Id', valueSearch: '' }},
  {{ name: 'Campo 1', valueSearch: '' }},
  {{ name: 'Campo 2', valueSearch: '' }},
  {{ name: 'CPF', valueSearch: '' }},  
  {{ name: 'Ações', valueSearch: '' }},
];

const dataTable = reactive({{
  header: initialDataTableHeader,
  body: [],
  orderBy: {{ collumn: 'id', order: 'desc' }},
  newPage: 1,
  page: 1,
  perPage: 10,
  lastPage: 0,
  total: 0,
  isChecked: false,
}});

const form = reactive({{ ...initialForm }});

const loading = ref(false);

const cPage = computed(() => dataTable.page ?? 0);
const cLastPage = computed(() => dataTable.lastPage ?? 0);
const cTotal = computed(() => dataTable.total ?? 0);

const add = async () => {{
  await router.push({{
    name: '{route_base}-add',
  }});
}};

const searchFilter = async () => {{
  dataTable.newPage = 1;
  await table();
}};

const table = async (event) => {{
  try {{
    loading.value = true;
    const authStore = useAuthStore();

    if (event instanceof Object) dataTable.orderBy = event;

    const body = {{
      page: dataTable.newPage,
      per_page: dataTable.perPage,
      codctre: authStore.user.codctre,
      ...form,
      ...dataTable.orderBy,
    }};

    let data = await {camel}Service.table(body);

    dataTable.body = data.data;
    dataTable.lastPage = data.paginate.lastPage;
    dataTable.total = data.paginate.total;
    dataTable.page = data.paginate.currentPage;
    dataTable.perPage = data.paginate.perPage;
  }} catch (error) {{
    console.error(error);
  }} finally {{
    loading.value = false;
  }}
}};

const clickTableMore = async (row) => {{
  await router.push({{
    name: '{route_base}-detail',
    params: {{ {id_field}: row.{id_field} }},
  }});
}};

watch(
  () => dataTable.newPage,
  (newPage) => {{
    if (newPage !== dataTable.page) {{
      table();
    }}
  }},
);

watch(
  () => dataTable.perPage,
  () => {{
    table();
  }},
);

onMounted(async () => {{
  await table();
}});
</script>
"""