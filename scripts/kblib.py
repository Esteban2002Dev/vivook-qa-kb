"""Utilidades compartidas por los scripts de vivook-qa-kb (solo lectura de la base)."""
import hashlib, os, re

try:
    import yaml  # PyYAML
except ImportError:  # pragma: no cover
    raise SystemExit("Falta PyYAML: python -m pip install -r scripts/requirements.txt")

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

# carpeta de primer nivel -> categoría esperada
LAYERS = {
    "00-reglas-qa": "qa-rule",
    "10-plataforma": "platform",
    "20-proyectos": "project",
    "30-dominios": "domain",
    "40-epicas": "epic",
    "50-estrategias-prueba": "test-strategy",
    "60-datos-qa": "qa-data",
    "inbox": "inbox",
    "docs": "meta",
    "skills": "skill",
}
ID_PREFIX = {
    "qa-rule": "qa-", "platform": "plat-", "project": "proj-", "domain": "dom-", "epic": "epic-",
    "test-strategy": "strat-", "qa-data": "data-", "skill": "skill-", "inbox": "inbox-", "meta": "meta-",
}
ROOT_FILES = {"README.md", "AGENTS.md", "CLAUDE.md"}
# rutas (relativas, con /) que no llevan frontmatter de conocimiento
EXEMPT = (
    re.compile(r"^restricted/"),
    re.compile(r"^docs/migration/parts/"),
    re.compile(r"^skills/[^/]+/SKILL\.md$"),   # formato de skill (name/description)
)
FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)


def rel(path):
    return os.path.relpath(path, ROOT).replace("\\", "/")


def iter_markdown():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        r = rel(dirpath)
        dirnames[:] = [d for d in dirnames if not d.startswith(".") and d not in ("node_modules", "__pycache__")]
        for fn in filenames:
            if fn.endswith(".md"):
                yield os.path.join(dirpath, fn)


def read_frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = FM_RE.match(text)
    if not m:
        return None, text
    data = yaml.safe_load(m.group(1)) or {}
    # YAML convierte 2026-11-27 en date: normalizar a texto
    for k in ("documented_at", "verified_at"):
        if k in data and data[k] is not None and not isinstance(data[k], str):
            data[k] = str(data[k])
    return data, text[m.end():]


def is_exempt(relpath):
    return relpath in ROOT_FILES or any(p.search(relpath) for p in EXEMPT)


def sha256_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()
