"""
app.py
====================
Ponto de entrada do servidor MCP.
"""

from mcp.server.fastmcp import FastMCP
from mcp_vue3.tools.crud import gerar_crud, gerar_crud_vue2

mcp = FastMCP("mcp-vue3-python")

@mcp.tool()
def gerar_estrutura_vue(module_name: str, src_path: str) -> str:
    """
    Utilize esta tool para gerar a estrutura completa de um CRUD Vue 3.
    Ela cria automaticamente os arquivos base de Molecules, Organisms e Views.
    
    Args:
        module_name: Nome base do módulo em PascalCase ou camelCase (ex: 'MovCadastral')
        src_path: O caminho absoluto da pasta 'src' do workspace/projeto Vue atual. (ex: 'C:/projetos/meu-app/src')
    """
    return gerar_crud(module_name, src_path)

@mcp.tool()
def gerar_estrutura_vue2(module_name: str, src_path: str) -> str:
    """
    Utilize esta tool para gerar a estrutura completa de um CRUD Vue 2 (Options API).
    Ela cria automaticamente os arquivos base de Molecules, Organisms e Views.

    Args:
        module_name: Nome base do módulo em PascalCase ou camelCase (ex: 'MovCadastral')
        src_path: O caminho absoluto da pasta 'src' do workspace/projeto Vue atual. (ex: 'C:/projetos/meu-app/src')
    """
    return gerar_crud_vue2(module_name, src_path)


def main():
    mcp.run()

if __name__ == "__main__":
    main()