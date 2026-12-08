# Configuração do Sphinx - Documentação do Alerta Lila

project = "Alerta Lila"
author = "Equipe HexaMind"
copyright = "2026, Equipe HexaMind"
language = "pt_BR"

extensions = [
    "sphinx_copybutton",  # botão de copiar nos blocos de código
]

source_suffix = {".rst": "restructuredtext"}
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "requirements.txt"]

# ---------- Aparência ----------
html_theme = "furo"
html_title = "Alerta Lila"
html_static_path = ["_static"]
html_favicon = "_static/favicon.png"
html_css_files = [
    "https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap",
    "custom.css",
]

# Paleta oficial: lima #DFF1A3 | cinza #A1A3A6 | preto #000000
# lilás #D9ABEC | lavanda #E8E4F5 | roxo do logo #6A1FD0 -> #3F0099
html_theme_options = {
    "light_logo": "logo.png",
    "dark_logo": "logo.png",
    "light_css_variables": {
        "font-stack": "Nunito, system-ui, -apple-system, 'Segoe UI', sans-serif",
        "color-brand-primary": "#6A1FD0",
        "color-brand-content": "#6A1FD0",
        "color-sidebar-background": "#E8E4F5",
        "color-sidebar-background-border": "#D9ABEC",
        "color-sidebar-caption-text": "#3F0099",
        "color-sidebar-link-text--top-level": "#3F0099",
        "color-sidebar-item-background--hover": "#D9ABEC55",
        "color-sidebar-item-background--current": "#D9ABEC88",
        "color-link": "#6A1FD0",
        "color-link--hover": "#3F0099",
        "color-highlight-on-target": "#DFF1A3",
        "lila-card-bg": "#F6F2FB",
        "lila-card-border": "#D9ABEC",
        "lila-accent": "#DFF1A3",
        "lila-ink": "#1b1230",
    },
    "dark_css_variables": {
        "font-stack": "Nunito, system-ui, -apple-system, 'Segoe UI', sans-serif",
        "color-brand-primary": "#D9ABEC",
        "color-brand-content": "#D9ABEC",
        "color-background-primary": "#14101c",
        "color-background-secondary": "#1d1729",
        "color-sidebar-background": "#1d1729",
        "color-sidebar-background-border": "#3F0099",
        "color-sidebar-caption-text": "#DFF1A3",
        "color-sidebar-link-text--top-level": "#E8E4F5",
        "color-sidebar-item-background--hover": "#3F009966",
        "color-sidebar-item-background--current": "#3F009999",
        "color-link": "#D9ABEC",
        "color-link--hover": "#DFF1A3",
        "color-highlight-on-target": "#3F0099",
        "lila-card-bg": "#241c33",
        "lila-card-border": "#4b2a7a",
        "lila-accent": "#DFF1A3",
        "lila-ink": "#E8E4F5",
    },
}
