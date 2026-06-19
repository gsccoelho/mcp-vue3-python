"""
utils/path_finder.py
====================
Responsabilidades:
  1. Derivar todas as variantes de nomenclatura a partir do nome do módulo
     (PascalCase → camelCase, kebab-case, snake_case, id_field, route_base).
  2. Resolver o caminho-base do módulo no projeto Vue.
  3. Criar diretórios de forma segura (sem apagar o que já existe).
  4. Verificar se um arquivo já existe antes de escrevê-lo.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


# ---------------------------------------------------------------------------
# Conversões de nomenclatura
# ---------------------------------------------------------------------------

def to_kebab(name: str) -> str:
    """
    CtreProfissionais -> ctre-profissionais
    Insere hífen antes de cada letra maiúscula e converte para minúsculo.
    """
    return re.sub(r"([A-Z])", r"-\1", name).lstrip("-").lower()


def to_snake(name: str) -> str:
    """CtreProfissionais -> ctre_profissionais"""
    return to_kebab(name).replace("-", "_")


def to_camel(name: str) -> str:
    """CtreProfissionais -> ctreProfissionais (lowerCamelCase)"""
    return name[0].lower() + name[1:]


def to_pascal(name: str) -> str:
    """Garante PascalCase — útil quando a entrada já pode estar em outro formato."""
    return name[0].upper() + name[1:]


def derive_id_field(name: str) -> str:
    """CtreProfissionais -> id_ctre_profissionais"""
    return f"id_{to_snake(name)}"


def derive_route_base(name: str) -> str:
    """CtreProfissionais -> ctre-profissionais  (base da URL REST)"""
    return to_kebab(name)


def derive_label(name: str) -> str:
    """
    CtreProfissionais -> Ctre Profissionais
    Título legível para humanos, usado em <BaseTitle> e textos de tela.
    """
    return to_kebab(name).replace("-", " ").title()


# ---------------------------------------------------------------------------
# Estrutura de nomes do módulo (retornada como dataclass imutável)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ModuleNames:
    """Todas as variantes de nomenclatura derivadas de um módulo."""
    original:   str   # CtreProfissionais
    pascal:     str   # CtreProfissionais
    camel:      str   # ctreProfissionais
    kebab:      str   # ctre-profissionais
    snake:      str   # ctre_profissionais
    id_field:   str   # id_ctre_profissionais
    route_base: str   # ctre-profissionais
    label:      str   # Ctre Profissionais


def resolve_names(module: str) -> ModuleNames:
    """
    Ponto de entrada principal: recebe o nome do módulo em qualquer
    capitalização e devolve um ModuleNames com todas as variantes prontas.

    Exemplo:
        >>> n = resolve_names("CtreProfissionais")
        >>> n.camel
        'ctreProfissionais'
        >>> n.id_field
        'id_ctre_profissionais'
    """
    module = module.strip()
    return ModuleNames(
        original=module,
        pascal=to_pascal(module),
        camel=to_camel(module),
        kebab=to_kebab(module),
        snake=to_snake(module),
        id_field=derive_id_field(module),
        route_base=derive_route_base(module),
        label=derive_label(module),
    )


# ---------------------------------------------------------------------------
# Resolução de caminhos
# ---------------------------------------------------------------------------

PROJECT_ROOT = "/projeto-vue3/src"

# Raízes conhecidas dentro do projeto Vue. Cada "destino" de arquivo
# (view, molecule, organism, service...) é resolvido a partir de uma
# dessas raízes + a pasta dinâmica do módulo (camelCase).
ROOTS = {
    "views":     f"{PROJECT_ROOT}/views",
    "molecules": f"{PROJECT_ROOT}/components/molecules",
    "organisms": f"{PROJECT_ROOT}/components/organisms",
}

DEFAULT_SRC_ROOT = ROOTS["views"]  # mantido por retrocompatibilidade


# ---------------------------------------------------------------------------
# Resolução de caminhos
# ---------------------------------------------------------------------------

def resolve_base_path(module: str, src_path: str, provided: str = "", root: str = "views") -> Path:
    """
    Retorna o Path da pasta-raiz do módulo dentro do projeto Vue atual.

    - `src_path`: caminho absoluto até a pasta 'src' do projeto Vue atual.
    """
    if provided.strip():
        return Path(provided.strip().rstrip("/"))

    base = Path(src_path)
    roots = {
        "views":     base / "views",
        "molecules": base / "components" / "molecules",
        "organisms": base / "components" / "organisms",
    }

    root_path = roots.get(root, roots["views"])
    return root_path / to_camel(module.strip())


# ---------------------------------------------------------------------------
# Operações seguras de arquivo/diretório
# ---------------------------------------------------------------------------

def ensure_directory(path: Path) -> None:
    """
    Cria o diretório (e todos os pais necessários) se ele ainda não existir.
    Nunca apaga nem substitui pastas existentes.
    """
    path.mkdir(parents=True, exist_ok=True)


def file_exists(path: Path) -> bool:
    """Retorna True se o arquivo já existir no disco."""
    return path.is_file()


def write_file(path: Path, content: str) -> bool:
    """
    Escreve `content` em `path`, garantindo que o diretório pai exista.

    Regras:
      - Se o arquivo já existir  → NÃO sobrescreve, retorna False.
      - Se o arquivo não existir → cria e retorna True.
    """
    ensure_directory(path.parent)

    if file_exists(path):
        return False  # arquivo preservado

    path.write_text(content, encoding="utf-8")
    return True  # arquivo criado


# ---------------------------------------------------------------------------
# Relatório de saída padronizado
# ---------------------------------------------------------------------------

ICON_CREATED  = "✅ Criado"
ICON_SKIPPED  = "⚠️  Já existe (mantido)"


def file_report(path: Path, created: bool) -> str:
    """Formata a linha de resultado para o relatório final da tool."""
    icon = ICON_CREATED if created else ICON_SKIPPED
    return f"{icon}: {path}"