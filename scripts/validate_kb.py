#!/usr/bin/env python3
"""Valida la base de conocimiento.

  python scripts/validate_kb.py            # errores -> código de salida 1
  python scripts/validate_kb.py --strict   # las advertencias también fallan

Comprueba: frontmatter contra schemas/knowledge-entry.schema.json, IDs duplicados,
prefijo de ID y categoría según la carpeta, archivos fuera de las capas, fechas inválidas
o futuras, confianza verificada sin fuente/fecha, enlaces locales rotos, `related` y
`domain` inexistentes, y patrones de secretos (delegado en scan_secrets.py).
"""
import argparse, datetime, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kblib import ROOT, LAYERS, ID_PREFIX, iter_markdown, read_frontmatter, rel, is_exempt  # noqa: E402
import scan_secrets  # noqa: E402

try:
    import jsonschema
except ImportError:  # pragma: no cover
    raise SystemExit("Falta jsonschema: python -m pip install -r scripts/requirements.txt")

LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
KNOWN_SOURCE_PREFIXES = ("mem-", "skill-", "repo-", "qa-review", "AGSVK-", "agsvk-")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    schema = json.load(open(os.path.join(ROOT, "schemas", "knowledge-entry.schema.json"), encoding="utf-8"))
    validator = jsonschema.Draft7Validator(schema)
    errors, warnings = [], []
    ids, docs = {}, []
    today = datetime.date.today()
    domains = set(os.listdir(os.path.join(ROOT, "30-dominios"))) if os.path.isdir(os.path.join(ROOT, "30-dominios")) else set()

    for path in iter_markdown():
        r = rel(path)
        top = r.split("/")[0]
        if "/" not in r and r not in ("README.md", "AGENTS.md", "CLAUDE.md"):
            errors.append(f"{r}: archivo suelto en la raíz (fuera de las capas)")
            continue
        if "/" in r and top not in LAYERS and top not in ("restricted", "schemas", "scripts"):
            errors.append(f"{r}: carpeta '{top}' no es una capa conocida")
        if top in ("schemas", "scripts"):
            continue
        # enlaces locales (también en archivos exentos)
        body_all = open(path, encoding="utf-8").read()
        for target in LINK_RE.findall(body_all):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            t = target.split("#")[0]
            if not t:
                continue
            dest = os.path.normpath(os.path.join(os.path.dirname(path), t.replace("%20", " ")))
            if not os.path.exists(dest):
                (warnings if top == "inbox" else errors).append(f"{r}: enlace roto -> {target}")
        if is_exempt(r):
            continue
        try:
            fm, body = read_frontmatter(path)
        except Exception as ex:  # YAML inválido
            errors.append(f"{r}: frontmatter YAML inválido: {str(ex).splitlines()[0]}")
            continue
        if fm is None:
            if os.path.basename(r) == "README.md" and r.count("/") == 1 and top not in ("20-proyectos", "30-dominios", "50-estrategias-prueba"):
                continue  # README índice de capa: opcional
            errors.append(f"{r}: sin frontmatter YAML")
            continue
        for e in validator.iter_errors(fm):
            loc = "/".join(str(x) for x in e.absolute_path) or "(raíz)"
            errors.append(f"{r}: esquema [{loc}] {e.message}")
        cat = fm.get("category")
        exp = LAYERS.get(top)
        if exp and cat and cat != exp:
            errors.append(f"{r}: category '{cat}' no corresponde a la carpeta {top} (esperado '{exp}')")
        fid = fm.get("id")
        if fid:
            if cat in ID_PREFIX and not str(fid).startswith(ID_PREFIX[cat]):
                errors.append(f"{r}: id '{fid}' debe empezar con '{ID_PREFIX[cat]}'")
            if fid in ids:
                errors.append(f"{r}: id duplicado '{fid}' (también en {ids[fid]})")
            ids[fid] = r
        for k in ("documented_at", "verified_at"):
            v = fm.get(k)
            if v:
                try:
                    d = datetime.date.fromisoformat(v)
                    if d > today:
                        errors.append(f"{r}: {k} {v} está en el futuro")
                except ValueError:
                    errors.append(f"{r}: {k} '{v}' no es una fecha válida")
        if fm.get("verified_at") and fm.get("documented_at") and fm["verified_at"] > today.isoformat():
            pass
        if fm.get("confidence") in ("verified-code", "verified-test") and not fm.get("verified_at"):
            errors.append(f"{r}: confianza {fm['confidence']} sin verified_at")
        if fm.get("sensitivity") == "restricted":
            errors.append(f"{r}: sensitivity restricted no puede versionarse; muévelo a restricted/")
        for s in fm.get("sources") or []:
            ref = str(s.get("reference", ""))
            if s.get("type") in ("memory", "skill", "repo-doc", "qa-review", "pdf") and not ref.startswith(KNOWN_SOURCE_PREFIXES):
                warnings.append(f"{r}: fuente '{ref}' no usa el formato <source_id>/<ruta>")
        dom = fm.get("domain")
        if dom and domains and dom not in domains:
            warnings.append(f"{r}: domain '{dom}' no existe en 30-dominios/")
        docs.append((r, fm))

    for r, fm in docs:
        for rid in fm.get("related") or []:
            if rid not in ids:
                warnings.append(f"{r}: related '{rid}' no existe")

    sec = scan_secrets.scan(ROOT)
    for f, line, kind in sec:
        errors.append(f"{f}:{line}: posible secreto ({kind})")

    for w in warnings:
        print("ADVERTENCIA", w)
    for e in errors:
        print("ERROR", e)
    print(f"\nDocumentos con metadatos: {len(docs)} · IDs únicos: {len(ids)} · errores: {len(errors)} · advertencias: {len(warnings)}")
    sys.exit(1 if errors or (a.strict and warnings) else 0)


if __name__ == "__main__":
    main()
