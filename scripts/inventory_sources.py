#!/usr/bin/env python3
"""Inventario y respaldo de fuentes de conocimiento (solo lectura sobre los originales).

Uso:
  python scripts/inventory_sources.py --config sources.local.json [--backup-dir DIR]

- Lee `sources.local.json` (NO versionado; ver sources.example.json).
- Recorre cada raíz con sus patrones, calcula SHA-256, tamaño y fecha de modificación.
- Escribe el manifiesto en <backup-dir>/source-manifest.json (fuera del repo: contiene rutas locales).
- Si se da --backup-dir, copia cada archivo conservando la ruta relativa por raíz.
- Nunca modifica ni borra los originales.
Solo usa la biblioteca estándar.
"""
import argparse, fnmatch, hashlib, json, os, shutil, sys
from datetime import datetime, timezone


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def walk(root, include, exclude, max_depth):
    root = os.path.normpath(root)
    base_depth = root.count(os.sep)
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root).replace("\\", "/")
        dirnames[:] = [d for d in dirnames if not any(
            fnmatch.fnmatch(d, e) or fnmatch.fnmatch(f"{rel_dir}/{d}".lstrip("./"), e) for e in exclude)]
        if max_depth is not None and dirpath.count(os.sep) - base_depth >= max_depth:
            dirnames[:] = []
        for fn in filenames:
            rel = os.path.normpath(os.path.join(rel_dir, fn)).replace("\\", "/")
            if any(fnmatch.fnmatch(fn, e) or fnmatch.fnmatch(rel, e) for e in exclude):
                continue
            if include and not any(fnmatch.fnmatch(fn, p) for p in include):
                continue
            yield os.path.join(dirpath, fn), rel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--backup-dir")
    a = ap.parse_args()
    cfg = json.load(open(a.config, encoding="utf-8"))
    entries = []
    for src in cfg["sources"]:
        for full, rel in walk(src["root"], src.get("include", []), src.get("exclude", []), src.get("max_depth")):
            st = os.stat(full)
            e = {
                "source_id": src["id"],
                "root": src["root"],
                "relative_path": rel,
                "size": st.st_size,
                "modified": datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat(timespec="seconds"),
                "sha256": sha256(full),
            }
            entries.append(e)
            if a.backup_dir:
                dst = os.path.join(a.backup_dir, "files", src["id"], rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(full, dst)
    out = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "file_count": len(entries), "files": entries}
    target = os.path.join(a.backup_dir, "source-manifest.json") if a.backup_dir else "source-manifest.json"
    with open(target, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    by = {}
    for e in entries:
        by[e["source_id"]] = by.get(e["source_id"], 0) + 1
    print(json.dumps({"total": len(entries), "por_fuente": by, "manifest": target}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    sys.exit(main())
