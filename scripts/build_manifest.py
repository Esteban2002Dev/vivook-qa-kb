#!/usr/bin/env python3
"""Genera kb-manifest.json a partir del frontmatter (única fuente de verdad: los .md).

  python scripts/build_manifest.py          # escribe kb-manifest.json
  python scripts/build_manifest.py --check  # falla si el manifiesto versionado no está al día

El manifiesto no copia contenido: solo índice, metadatos, relaciones y hash de cada archivo.
Es determinista (sin fecha de generación) para que un diff solo muestre cambios reales.
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kblib import ROOT, LAYERS, iter_markdown, read_frontmatter, rel, is_exempt, sha256_file  # noqa: E402

FORMAT_VERSION = "1.0.0"
LAYER_INFO = [
    ("00-reglas-qa", "qa-rule", "Reglas de QA transversales: alcance, veredictos, legacy, seguridad, evidencias"),
    ("10-plataforma", "platform", "Arquitectura, ambientes, servicios, roles y glosario de Vivook"),
    ("20-proyectos", "project", "Conocimiento técnico por aplicación o repositorio"),
    ("30-dominios", "domain", "Reglas de negocio transversales por dominio funcional"),
    ("40-epicas", "epic", "Contexto histórico de iniciativas y registro de tickets revisados"),
    ("50-estrategias-prueba", "test-strategy", "Procedimientos por tipo de ejecución (API, Playwright, móvil, código, manual)"),
    ("60-datos-qa", "qa-data", "Entornos y datos de prueba autorizados para documentación"),
    ("skills", "skill", "Skills portables que consultan las capas"),
    ("inbox", "inbox", "Conocimiento pendiente de validación humana (no canónico)"),
    ("docs", "meta", "Arquitectura de la base, contribución, portabilidad, migración"),
]
FIELDS = ("id", "title", "category", "domain", "projects", "repositories", "tags", "keywords", "confidence",
          "status", "sensitivity", "documented_at", "verified_at", "related")


def build():
    docs = []
    for path in sorted(iter_markdown()):
        r = rel(path)
        if is_exempt(r) or r.split("/")[0] not in LAYERS:
            continue
        try:
            fm, _ = read_frontmatter(path)
        except Exception:
            continue
        if not fm or "id" not in fm:
            continue
        d = {"path": r}
        for k in FIELDS:
            if fm.get(k) not in (None, [], ""):
                d[k] = fm[k]
        d["source_refs"] = [s.get("reference") for s in fm.get("sources") or []]
        d["sha256"] = sha256_file(path)
        docs.append(d)
    docs.sort(key=lambda d: d["path"])
    idx = {"by_project": {}, "by_domain": {}, "by_tag": {}, "by_repository": {}}
    for d in docs:
        for p in d.get("projects", []):
            idx["by_project"].setdefault(p, []).append(d["id"])
        if d.get("domain"):
            idx["by_domain"].setdefault(d["domain"], []).append(d["id"])
        for t in d.get("tags", []):
            idx["by_tag"].setdefault(t, []).append(d["id"])
        for repo in d.get("repositories", []):
            idx["by_repository"].setdefault(repo, []).append(d["id"])
    for k in idx:
        idx[k] = dict(sorted(idx[k].items()))
    relations = [{"from": d["id"], "to": t} for d in docs for t in d.get("related", [])]
    return {
        "format_version": FORMAT_VERSION,
        "schema": "schemas/knowledge-entry.schema.json",
        "layers": [{"path": p, "category": c, "description": t} for p, c, t in LAYER_INFO],
        "document_count": len(docs),
        "documents": docs,
        "indexes": idx,
        "relations": relations,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    data = json.dumps(build(), ensure_ascii=False, indent=1) + "\n"
    target = os.path.join(ROOT, "kb-manifest.json")
    if a.check:
        cur = open(target, encoding="utf-8").read() if os.path.exists(target) else ""
        if cur != data:
            print("kb-manifest.json no está al día: corre python scripts/build_manifest.py")
            sys.exit(1)
        print("kb-manifest.json al día")
        return
    open(target, "w", encoding="utf-8", newline="\n").write(data)
    print(f"kb-manifest.json: {json.loads(data)['document_count']} documentos")


if __name__ == "__main__":
    main()
