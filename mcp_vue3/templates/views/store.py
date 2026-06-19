"""
templates/views/store.py
=======================================
Responsabilidade única: receber um ModuleNames e devolver o conteúdo
completo do arquivo de formulário/Store da View como string.

Este é o arquivo de cadastro e edição (store). Ele:
  - Importa o StoreOrganism correspondente.
  - Importa o Service correspondente para chamadas de API (post/patch/edit).
  - Controla o estado de loading e validação de rotas (criação vs edição).

Não escreve nada em disco — isso é responsabilidade de tools/crud.py.
"""

from __future__ import annotations

from mcp_vue3.utils.path_finder import ModuleNames


def render(names: ModuleNames) -> str:
    """
    Gera o conteúdo da View de store (cadastro/edição) para o módulo informado.
    """
    pascal = names.pascal          # Ex: CtreProfissionais
    camel = names.camel            # Ex: ctreProfissionais
    route_base = names.route_base  # Ex: ctre-profissionais
    id_field = names.id_field      # Ex: id_ctre_profissionais

    return f"""\
<template>
  <Alert ref="alert" />
  <{pascal}StoreOrganism
    :form="form"
    :loading="loading"
    @back="back"
    @save="save"    
    
  />
</template>

<script setup>
import Alert from '../../components/atoms/alert/Alert.vue';
import {pascal}StoreOrganism from '@/components/organism/{camel}/{pascal}StoreOrganism.vue';
import {camel}Service from './services/{camel}Service.js';
import {{ onMounted, ref, reactive }} from 'vue';
import {{ useAuthStore }} from '@/stores/auth.js';
import {{ useRoute, useRouter }} from 'vue-router';

const router = useRouter();
const route = useRoute();
const loading = ref(false);
const alert = ref(null);

const initialForm = {{
  campo_1: '',
  campo_2: '',
  nr_cpf: '',
  fl_ativo: '',
  disabled: {{
    nr_cpf: false,
  }},
}};

const form = reactive({{ ...initialForm }});

const back = async () => {{
  await router.push({{ name: '{route_base}' }});
}};

const edit = async () => {{
  try {{
    loading.value = true;
    const id = route.params.{id_field};

    if (!id) return;

    const authStore = useAuthStore();

    const body = {{
      codctre: authStore.user.codctre,
      id: id,
    }};

    let {{ data: response }} = await {camel}Service.edit(id, body);

    Object.assign(form, response);
  }} catch (error) {{
    console.error(error);
  }} finally {{
    loading.value = false;
  }}
}};

const save = async () => {{
  try {{
    loading.value = true;   

    const authStore = useAuthStore();

    const body = {{
      codctre: authStore.user.codctre,
      ...form,
    }};

    if (route.params.{id_field}) {{
      await {camel}Service.patch(route.params.{id_field}, body);
    }} else {{
      await {camel}Service.post(body);
    }}

    await alert.value.show({{
      message: 'Registro salvo com sucesso!',
    }});

    await back();
  }} catch (error) {{
    console.error(error);
    await alert.value.show({{
      message: 'Erro ao salvar o registro!',
    }});
  }} finally {{
    loading.value = false;
  }}
}};

onMounted(async () => {{
  const id = route.params.{id_field};

  if (id) {{
    form.disabled.nr_cpf = true;
    await edit();
  }}
}});
</script>
"""