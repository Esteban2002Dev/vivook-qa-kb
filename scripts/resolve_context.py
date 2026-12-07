#!/usr/bin/env python3
"""Implementación de referencia del contrato KnowledgeProvider.resolveContext (ver docs/auto-qa-integration.md).

  python scripts/resolve_context.py --request req.json [--with-content]
  python scripts/resolve_context.py --ticket AGSVK-5447 --description "doble timbrado CFDI" \
      --repo vivook-nest-api --repo vivook-angular --epic AGSVK-4458

Solo lee kb-manifest.json y los .md. No llama a Jira, GitHub ni a ningún servicio.
Devuelve JSON: documentos seleccionados (con motivo, confianza, procedencia y hash),
advertencias, información faltante, archivos omitidos y versión de la base.
"""
import argparse, json, os, re, subprocess, sys, unicodedata, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kblib import ROOT, read_frontmatter  # noqa: E402

ALWAYS_CATEGORIES = {"qa-rule"}
ALWAYS_IDS = {"plat-ambientes", "plat-arquitectura-general", "data-entornos-autorizados", "data-fixtures-publicables"}
# ejecutor por proyecto (por si una estrategia no declara projects)
STRATEGY_BY_PROJECT = {
    "backend-nest": ["api", "code-review"], "backend-node": ["api", "code-review"],
    "web-angular": ["playwright-web", "code-review"], "legacy-php-mithril": ["playwright-web", "manual"],
    "mobile": ["mobile"], "aria": ["manual", "api"], "monato": ["api", "code-review"],
    "crm": ["playwright-web", "manual"], "marketing-seo": ["playwright-web", "manual"],
}
STALE_DAYS = 60


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def kb_version():
    try:
        r = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=ROOT, capture_output=True, text=True)
        sha = r.stdout.strip() if r.returncode == 0 else ""
        dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return (sha or "sin-commit") + ("+cambios-locales" if dirty else "")
    except OSError:
        return "desconocida"


def resolve(req, with_content=False):
    man = json.load(open(os.path.join(ROOT, "kb-manifest.json"), encoding="utf-8"))
    docs = man["documents"]
    by_id = {d["id"]: d for d in docs}
    text = norm(" ".join([req.get("description", ""), " ".join(req.get("tags") or [])]))
    words = set(re.findall(r"[a-z0-9-]{3,}", text))
    selected, warnings, missing = {}, [], []

    def pick(d, reason):
        selected.setdefault(d["id"], {"doc": d, "reasons": []})["reasons"].append(reason)

    # 1. reglas y plataforma base
    for d in docs:
        if d["category"] in ALWAYS_CATEGORIES and d.get("status") != "deprecated":
            pick(d, "regla QA transversal")
        if d["id"] in ALWAYS_IDS:
            pick(d, "contexto base de plataforma")
    # 2. proyectos por repositorio
    projects = set()
    for repo in req.get("affectedRepositories") or []:
        short = repo.split("/")[-1].lower()
        ids = man["indexes"]["by_repository"].get(short)
        if not ids:  # nombre corto o parcial: "nest" -> vivook-nest-api
            cands = [r for r in man["indexes"]["by_repository"] if short in r]
            ids = sorted({i for r in cands for i in man["indexes"]["by_repository"][r]}) if len(cands) == 1 else None
        if not ids:
            missing.append(f"repositorio sin documento en 20-proyectos: {repo}")
            continue
        for i in ids:
            pick(by_id[i], f"repositorio afectado {repo}")
            projects.update(by_id[i].get("projects", []))
    # 3. palabras clave / tags en la descripción
    for d in docs:
        if d["category"] in ("inbox", "meta", "skill"):
            continue
        # proyectos: solo por keywords curadas (sus tags son demasiado genéricos, p. ej. "legacy")
        keys = {norm(k) for k in (d.get("keywords", []) if d["category"] == "project" else d.get("tags", []) + d.get("keywords", []))}
        hit = sorted(k for k in keys if k in words or (len(k) > 4 and k in text))
        if hit and d["category"] in ("domain", "platform", "project", "qa-data"):
            pick(d, "coincide con: " + ", ".join(hit[:5]))
            if d["category"] == "project":
                projects.update(d.get("projects", []))
    # 4. épicas
    for key in req.get("epicKeys") or []:
        num = re.sub(r"\D", "", key)
        hits = [d for d in docs if d["category"] == "epic" and num and num in d["id"]]
        for d in hits:
            pick(d, f"épica {key}")
            if d.get("domain") and d["domain"] in man["indexes"]["by_domain"]:
                for i in man["indexes"]["by_domain"][d["domain"]]:
                    if by_id[i]["category"] == "domain":
                        pick(by_id[i], f"dominio de la épica {key}")
        if not hits:
            missing.append(f"épica sin documento en 40-epicas: {key}")
    # 5. historial del ticket en el registro
    tk = req.get("ticketKey", "")
    if tk:
        for d in docs:
            if d["path"].startswith("40-epicas/registro-de-tickets/"):
                body = open(os.path.join(ROOT, d["path"]), encoding="utf-8").read()
                if re.search(rf"\b{re.escape(tk)}\b", body):
                    pick(d, f"{tk} aparece en el registro de tickets")
    # 6. dominios de los proyectos seleccionados no se cargan en bloque: solo por coincidencia
    # 7. estrategias según proyectos
    for p in sorted(projects):
        for s in STRATEGY_BY_PROJECT.get(p, []):
            d = next((x for x in docs if x["path"].startswith(f"50-estrategias-prueba/{s}/") and x["path"].endswith("README.md")), None)
            if d:
                pick(d, f"estrategia para {p}")
            else:
                missing.append(f"sin estrategia documentada: {s}")
    if not any(v["doc"]["category"] == "domain" for v in selected.values()):
        missing.append("ningún dominio de 30-dominios coincidió con la descripción: revisar manualmente")
    # advertencias de vigencia
    today = datetime.date.today()
    out_docs = []
    for v in sorted(selected.values(), key=lambda v: v["doc"]["path"]):
        d = v["doc"]
        if d.get("status") in ("conflict", "requires-validation", "historical"):
            warnings.append(f"{d['id']}: status {d['status']}")
        if d.get("confidence") in ("inferred", "pending-validation"):
            warnings.append(f"{d['id']}: confianza {d['confidence']}")
        if d.get("documented_at"):
            age = (today - datetime.date.fromisoformat(d["documented_at"])).days
            if age > STALE_DAYS and d["category"] not in ("qa-rule",):
                warnings.append(f"{d['id']}: documentado hace {age} días; puede estar desactualizado")
        item = {k: d.get(k) for k in ("id", "path", "title", "category", "confidence", "status", "documented_at", "verified_at", "sha256")}
        item["reasons"] = v["reasons"]
        item["sources"] = d.get("source_refs", [])
        if with_content:
            _, body = read_frontmatter(os.path.join(ROOT, d["path"]))
            item["content"] = body
        out_docs.append(item)
    hints = []
    if tk:
        for d in docs:
            if d["category"] == "inbox":
                body = open(os.path.join(ROOT, d["path"]), encoding="utf-8").read()
                if re.search("(?<![A-Za-z0-9])" + re.escape(tk) + "(?![0-9])", body):
                    hints.append(d["path"])
    omitted = sorted(d["path"] for d in docs if d["id"] not in selected and d["category"] not in ("meta", "skill", "inbox"))
    return {
        "kbVersion": kb_version(),
        "formatVersion": man["format_version"],
        "request": req,
        "documents": out_docs,
        "warnings": warnings,
        "missing": missing,
        "inboxHints": hints,  # no canónico: pending-validation
        "omitted": omitted,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--request")
    ap.add_argument("--ticket", default="")
    ap.add_argument("--description", default="")
    ap.add_argument("--repo", action="append", default=[])
    ap.add_argument("--epic", action="append", default=[])
    ap.add_argument("--tag", action="append", default=[])
    ap.add_argument("--with-content", action="store_true")
    a = ap.parse_args()
    if a.request:
        req = json.load(open(a.request, encoding="utf-8"))
    else:
        req = {"ticketKey": a.ticket, "description": a.description, "affectedRepositories": a.repo,
               "epicKeys": a.epic, "tags": a.tag}
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # consola de Windows en cp1252
    json.dump(resolve(req, a.with_content), sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    main()
