"""
templates_vue2/views/index.py
=======================================
"""

from __future__ import annotations
from mcp_vue3.utils.path_finder import ModuleNames

def render(names: ModuleNames) -> str:
    pascal = names.pascal
    camel = names.camel
    route_base = names.route_base
    id_field = names.id_field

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

<script>
import Alert from '@/components/atoms/alert/Alert.vue';
import {pascal}Organism from '@/components/organisms/{camel}/{pascal}Organism.vue';
import {camel}Service from './services/{camel}Service.js';
import {{ mapState }} from 'vuex'; // Adaptar se for outro state manager

export default {{
  name: '{pascal}View',
  components: {{
    Alert,
    {pascal}Organism,
  }},
  data() {{
    return {{
      loading: false,
      form: {{
        id: '',
        campo_1: '',
        campo_2: '',
        nr_cpf: '',
      }},
      dataTable: {{
        header: [
          {{ name: 'Id', valueSearch: '' }},
          {{ name: 'Campo 1', valueSearch: '' }},
          {{ name: 'Campo 2', valueSearch: '' }},
          {{ name: 'CPF', valueSearch: '' }},
          {{ name: 'Ações', valueSearch: '' }},
        ],
        body: [],
        orderBy: {{ collumn: 'id', order: 'desc' }},
        newPage: 1,
        page: 1,
        perPage: 10,
        lastPage: 0,
        total: 0,
        isChecked: false,
      }},
    }};
  }},
  computed: {{
    ...mapState('auth', ['user']), // Exemplo de uso com vuex para auth
    cPage() {{
      return this.dataTable.page || 0;
    }},
    cLastPage() {{
      return this.dataTable.lastPage || 0;
    }},
    cTotal() {{
      return this.dataTable.total || 0;
    }},
  }},
  watch: {{
    'dataTable.newPage': function(newPage) {{
      if (newPage !== this.dataTable.page) {{
        this.table();
      }}
    }},
    'dataTable.perPage': function() {{
      this.table();
    }},
  }},
  async mounted() {{
    await this.table();
  }},
  methods: {{
    async add() {{
      await this.$router.push({{
        name: '{route_base}-add',
      }});
    }},
    async searchFilter() {{
      this.dataTable.newPage = 1;
      await this.table();
    }},
    clear() {{
      this.form = {{
        id: '',
        campo_1: '',
        campo_2: '',
        nr_cpf: '',
      }};
      this.searchFilter();
    }},
    async table(event) {{
      try {{
        this.loading = true;

        if (event instanceof Object) this.dataTable.orderBy = event;

        // Se usar Vuex 'user' para codctre:
        const codctre = this.user ? this.user.codctre : '';

        const body = {{
          page: this.dataTable.newPage,
          per_page: this.dataTable.perPage,
          codctre: codctre,
          ...this.form,
          ...this.dataTable.orderBy,
        }};

        let data = await {camel}Service.table(body);

        this.dataTable.body = data.data;
        this.dataTable.lastPage = data.paginate.lastPage;
        this.dataTable.total = data.paginate.total;
        this.dataTable.page = data.paginate.currentPage;
        this.dataTable.perPage = data.paginate.perPage;
      }} catch (error) {{
        console.error(error);
      }} finally {{
        this.loading = false;
      }}
    }},
    async clickTableMore(row) {{
      await this.$router.push({{
        name: '{route_base}-detail',
        params: {{ {id_field}: row.{id_field} }},
      }});
    }},
  }},
}};
</script>
"""