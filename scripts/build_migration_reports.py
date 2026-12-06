#!/usr/bin/env python3
"""Genera docs/migration/source-inventory.md y source-to-knowledge-map.md.

  python scripts/build_migration_reports.py --backup <carpeta del respaldo>

Entradas: <backup>/source-manifest.json (inventario con SHA-256) y las tablas de
trazabilidad de docs/migration/parts/*.md. Solo lee el respaldo; no toca originales.
Las rutas absolutas de origen se muestran con %USERPROFILE% y se agrupan por source_id.
"""
import argparse, collections, glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kblib import ROOT  # noqa: E402
import scan_secrets  # noqa: E402

TYPE = {
    "mem-": "memoria de agente", "skill-": "skill", "repo-vivook-qa-docs": "doc de repo (Vivook-QA)",
    "repo-auto-qa-docs": "doc de repo (Auto-QA)", "qa-review-pdf": "PDF de QA REVIEW",
}
ACTIONS = ("consolidada", "migrada", "excluida", "pendiente")
SENSITIVE_KINDS = {"jwt", "bearer", "github-token", "aws-key", "api-key", "atlassian-token", "private-key", "password-assign", "clabe", "card", "phone-mx"}


def src_type(sid, rel):
    for k, v in TYPE.items():
        if sid.startswith(k):
            return v
    if sid == "qa-review-text":
        n = rel.split("/")[-1]
        if n.startswith("plan-pruebas"):
            return "plan de pruebas"
        if n.startswith("resultado"):
            return "resultados de QA"
        if rel.startswith("evidencia-") or "/evidencias/" in rel:
            return "evidencia (texto)"
        return "nota / documento de QA"
    return "otro"


def topic(path):
    try:
        t = open(path, encoding="utf-8", errors="replace").read(4000)
    except OSError:
        return ""
    m = re.search(r"^description:\s*[\"']?(.+?)[\"']?\s*$", t, re.M) or re.search(r"^#\s+(.+)$", t, re.M)
    txt = m.group(1) if m else ""
    txt = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "‹correo›", txt)  # no copiar correos reales
    return txt[:140]


def parse_parts():
    """Devuelve {ref_normalizada: [(parte, destinos, accion, notas)]}"""
    rows = collections.defaultdict(list)
    for p in sorted(glob.glob(os.path.join(ROOT, "docs", "migration", "parts", "*.md"))):
        part = os.path.splitext(os.path.basename(p))[0]
        in_trace = False
        for line in open(p, encoding="utf-8"):
            if line.startswith("## "):
                in_trace = "trazabilidad" in line.lower()
                continue
            if not in_trace or not line.startswith("|") or re.match(r"^\|\s*:?-{2,}", line):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 3 or cells[0].lower().startswith("fuente"):
                continue
            ref = cells[0].strip("`* ")
            act = next((a for a in ACTIONS if a in cells[2].lower()), cells[2].lower()[:20])
            rows[ref].append((part, cells[1], act, cells[3] if len(cells) > 3 else ""))
    return rows


def match(rows, sid, rel):
    full = f"{sid}/{rel}"
    hits = []
    for ref, v in rows.items():
        r = ref.replace("\\", "/").lstrip("./")
        if r == full or r == rel or (r.endswith("/" + rel) and len(rel) > 6) or (sid.startswith("mem-") and r == rel.split("/")[-1] and sid in ("mem-qa-review",)):
            hits += v
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backup", required=True)
    a = ap.parse_args()
    man = json.load(open(os.path.join(a.backup, "source-manifest.json"), encoding="utf-8"))
    rows = parse_parts()
    home = os.path.expanduser("~").replace("\\", "/")
    by_hash = collections.defaultdict(list)
    for f in man["files"]:
        by_hash[f["sha256"]].append(f"{f['source_id']}/{f['relative_path']}")
    roots = {}
    inv, trace, status_count = [], [], collections.Counter()
    unmatched = []
    for f in man["files"]:
        sid, rel = f["source_id"], f["relative_path"]
        roots[sid] = f["root"].replace("\\", "/").replace(home, "%USERPROFILE%")
        path = os.path.join(a.backup, "files", sid, rel)
        hits = match(rows, sid, rel)
        acts = sorted({h[2] for h in hits})
        dests = sorted({h[1] for h in hits if h[1] and h[1] != "—"})
        parts = sorted({h[0] for h in hits})
        if not hits:
            state = "sin trazabilidad"
            unmatched.append(f"{sid}/{rel}")
        elif "pendiente" in acts and not ({"migrada", "consolidada"} & set(acts)):
            state = "pendiente"
        elif acts == ["excluida"]:
            state = "excluida"
        else:
            state = "migrada" if {"migrada", "consolidada"} & set(acts) else ", ".join(acts)
        status_count[state] += 1
        sens = "interna"
        if not rel.lower().endswith(".pdf"):
            try:
                kinds = {k for _, _, k in scan_secrets.scan_text(rel, open(path, encoding="utf-8", errors="replace").read())}
            except OSError:
                kinds = set()
            if kinds & SENSITIVE_KINDS:
                sens = "restringida (" + ", ".join(sorted(kinds & SENSITIVE_KINDS)) + ")"
            elif "email" in kinds:
                sens = "interna (correos)"
        dup = [x for x in by_hash[f["sha256"]] if x != f"{sid}/{rel}"]
        cat = sorted({re.match(r"`?([0-9]{2}-[a-z-]+|inbox|docs|skills|restricted)", d.strip("` ")).group(1)
                      for h in hits for d in re.split(r"[,;<br>]+", h[1]) if re.match(r"`?([0-9]{2}-[a-z-]+|inbox|docs|skills|restricted)", d.strip("` "))})
        inv.append((f"{sid}/{rel}", src_type(sid, rel), topic(path).replace("|", "/"), ", ".join(cat) or "—", sens,
                    f["modified"][:10], "igual a " + ", ".join(dup) if dup else "", state))
        notes = "; ".join(sorted({h[3] for h in hits if h[3]}))[:300].replace("\n", " ")
        trace.append((f"{sid}/{rel}", "<br>".join(dests)[:600] or "—", state, ", ".join(parts) or "—", notes))

    out = os.path.join(ROOT, "docs", "migration")
    head = ("---\nid: meta-{id}\ntitle: {title}\ncategory: meta\nprojects: []\ntags: [migracion]\nsources:\n"
            "  - type: decision\n    reference: generado por scripts/build_migration_reports.py\n"
            "documented_at: 2026-12-06\nverified_at: null\nconfidence: documented\nstatus: current\nsensitivity: internal\n---\n\n")
    with open(os.path.join(out, "source-inventory.md"), "w", encoding="utf-8", newline="\n") as w:
        w.write(head.format(id="source-inventory", title="Inventario de fuentes de la migración (2026-12-06)"))
        w.write("# Inventario de fuentes\n\nGenerado por `scripts/build_migration_reports.py` desde el manifiesto del respaldo "
                "(SHA-256 de cada archivo en `source-manifest.json` del respaldo) y las tablas de `docs/migration/parts/`. "
                "La columna *Sensibilidad* sale de un escaneo automático de patrones sobre la fuente original: indica que la "
                "fuente contiene ese tipo de dato, no que se haya copiado a la base.\n\n")
        w.write(f"Total: **{len(inv)} archivos**. Estado: " + ", ".join(f"{k}: {v}" for k, v in sorted(status_count.items())) + ".\n\n")
        w.write("## Raíces de origen\n\n| source_id | Ruta de origen | Archivos |\n|---|---|---|\n")
        cnt = collections.Counter(f["source_id"] for f in man["files"])
        for sid in sorted(roots):
            w.write(f"| `{sid}` | `{roots[sid]}` | {cnt[sid]} |\n")
        w.write("\n## Fuentes\n\n| Fuente | Tipo | Tema principal | Categoría (destino) | Sensibilidad | Modificado | Duplicados | Estado |\n|---|---|---|---|---|---|---|---|\n")
        for r in sorted(inv):
            w.write("| `" + r[0] + "` | " + " | ".join(r[1:]) + " |\n")
    with open(os.path.join(out, "source-to-knowledge-map.md"), "w", encoding="utf-8", newline="\n") as w:
        w.write(head.format(id="source-to-knowledge-map", title="Matriz de trazabilidad fuente → conocimiento"))
        w.write("# Matriz de trazabilidad\n\nCada fuente inventariada con su destino, exclusión justificada o pendiente. "
                "Detalle de cada parte (contradicciones, exclusiones sensibles, pendientes) en `docs/migration/parts/`.\n\n")
        w.write("| Fuente | Destino(s) | Estado | Parte | Notas |\n|---|---|---|---|---|\n")
        for r in sorted(trace):
            w.write("| `" + r[0] + "` | " + " | ".join(x.replace("|", "/") for x in r[1:]) + " |\n")
    print(json.dumps({"total": len(inv), "estado": status_count, "sin_trazabilidad": unmatched[:400]}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
