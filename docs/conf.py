from types import SimpleNamespace
from docutils import nodes
from docutils.parsers.rst import roles

# ... resto da configuração igual ...

def destaque_lilas_claro_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    node = nodes.inline(rawtext, "", classes=["destaque-lilas-claro"])
    memo = SimpleNamespace(
        document=inliner.document,
        reporter=inliner.reporter,
        language=inliner.language,
    )
    children, messages = inliner.parse(text, lineno, memo, node)
    node += children
    return [node], messages

roles.register_local_role("destaque-lilas-claro", destaque_lilas_claro_role)