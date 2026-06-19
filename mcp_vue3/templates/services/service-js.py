"""
templates/services/service_js.py
=================================
Responsabilidade única: receber um ModuleNames e devolver o conteúdo
completo do arquivo <camelCase>Service.js como string.

Não escreve nada em disco — isso é responsabilidade de tools/crud.py.
"""

from __future__ import annotations

from mcp_vue3.utils.path_finder import ModuleNames


def render(names: ModuleNames) -> str:
    """
    Gera o conteúdo do Service axios para o módulo informado.

    Métodos gerados:
      - table(body)              → GET    /<route_base>
      - edit(<id_field>, body)   → GET    /<route_base>/<id>
      - post(body)               → POST   /<route_base>
      - patch(<id_field>, body)  → PATCH  /<route_base>/<id>
      - delete(<id_field>)       → DELETE /<route_base>/<id>
    """
    id_field   = names.id_field
    route_base = names.route_base

    return f"""\
import axios from '@/utils/axios';

export default {{
  async table(body) {{
    const {{ data }} = await axios.get('/{route_base}', {{
      params: body,
    }});
    return data;
  }},

  async edit({id_field}, body) {{
    const {{ data }} = await axios.get(`/{route_base}/${{{id_field}}}`, {{
      params: body,
    }});
    return data;
  }},

  async post(body) {{
    const {{ data }} = await axios.post(`/{route_base}`, body);
    return data;
  }},

  async patch({id_field}, body) {{
    const {{ data }} = await axios.patch(`/{route_base}/${{{id_field}}}`, body);
    return data;
  }},

  async delete({id_field}) {{
    const {{ data }} = await axios.delete(`/{route_base}/${{{id_field}}}`);
    return data;
  }},
}};
"""