project = "Alerta Lila"
author = "Alisson Reis"
copyright = "2026, Alisson Reis"
language = "pt_BR"

extensions = [
    "myst_parser",        # permite escrever páginas em Markdown (.md)
    "sphinx_copybutton",  # botão de copiar nos blocos de código
]

source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_theme = "furo"
html_title = "Alerta Lila"
html_static_path = ["_static"]
html_css_files = ["custom.css"]

# Troque pelos hex da paleta do seu projeto
html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#7B3FA0",
        "color-brand-content": "#7B3FA0",
        "color-sidebar-background": "#F5EEFA",
        "color-sidebar-link-text--top-level": "#4A1F66",
    },
    "dark_css_variables": {
        "color-brand-primary": "#C9A0E8",
        "color-brand-content": "#C9A0E8",
        "color-sidebar-background": "#2A1738",
    },
}