"""
templates_vue2/views/store.py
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
    <{pascal}StoreOrganism
      :form="form"
      :loading="loading"
      @back="back"
      @save="save"
    />
  </div>
</template>

<script>
import Alert from '@/components/atoms/alert/Alert.vue';
import {pascal}StoreOrganism from '@/components/organisms/{camel}/{pascal}StoreOrganism.vue';
import {camel}Service from './services/{camel}Service.js';
import {{ mapState }} from 'vuex';

export default {{
  name: '{pascal}StoreView',
  components: {{
    Alert,
    {pascal}StoreOrganism,
  }},
  data() {{
    return {{
      loading: false,
      form: {{
        campo_1: '',
        campo_2: '',
        nr_cpf: '',
        fl_ativo: '',
        disabled: {{
          nr_cpf: false,
        }},
      }},
    }};
  }},
  computed: {{
    ...mapState('auth', ['user']),
  }},
  async mounted() {{
    const id = this.$route.params.{id_field};

    if (id) {{
      this.form.disabled.nr_cpf = true;
      await this.edit(id);
    }}
  }},
  methods: {{
    async back() {{
      await this.$router.push({{ name: '{route_base}' }});
    }},
    async edit(id) {{
      try {{
        this.loading = true;

        const codctre = this.user ? this.user.codctre : '';

        const body = {{
          codctre: codctre,
          id: id,
        }};

        let {{ data: response }} = await {camel}Service.edit(id, body);

        Object.assign(this.form, response);
      }} catch (error) {{
        console.error(error);
      }} finally {{
        this.loading = false;
      }}
    }},
    async save() {{
      try {{
        this.loading = true;

        const codctre = this.user ? this.user.codctre : '';

        const body = {{
          codctre: codctre,
          ...this.form,
        }};

        if (this.$route.params.{id_field}) {{
          await {camel}Service.patch(this.$route.params.{id_field}, body);
        }} else {{
          await {camel}Service.post(body);
        }}

        if (this.$refs.alert) {{
          await this.$refs.alert.show({{
            message: 'Registro salvo com sucesso!',
          }});
        }}

        await this.back();
      }} catch (error) {{
        console.error(error);
        if (this.$refs.alert) {{
          await this.$refs.alert.show({{
            message: 'Erro ao salvar o registro!',
          }});
        }}
      }} finally {{
        this.loading = false;
      }}
    }},
  }},
}};
</script>
"""