# Configuração do Sphinx - Documentação do Alerta Lila
# Mesmo formato do Manual de Consulta do PNCP (tema sphinx_rtd_theme),
# com as cores da identidade visual do Alerta Lila.

project = "Alerta Lila"
author = "Equipe HexaMind"
copyright = "2026, Equipe HexaMind"
release = "1.0"
language = "pt_BR"

extensions = [
    "sphinx_copybutton",
]

source_suffix = {".rst": "restructuredtext"}
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# ---------- Aparência ----------
html_theme = "sphinx_rtd_theme"
html_title = "Alerta Lila"
html_logo = "_static/img/logo-branco.png"
html_favicon = "_static/img/favicon.png"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_show_sourcelink = True

html_theme_options = {
    "style_nav_header_background": "#6A1FD0",
    "navigation_depth": 4,
    "collapse_navigation": False,
    "sticky_navigation": True,
    "titles_only": False,
}

def destaque_lilas_claro_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    node = nodes.inline(rawtext, text, classes=['destaque-lilas-claro'])
    return [node], []

roles.register_local_role('destaque-lilas-claro', destaque_lilas_claro_role)
