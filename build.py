#!/usr/bin/env python3
"""Construiește arhiva lui Nevo din folderul motor/ și actualizează manifestul.

  python3 build.py beta   "Notele pentru om (ce vede la anunțul de update)"
  python3 build.py stabil "Notele pentru om"

Versiunea se ia din motor/VERSION. Arhiva are un singur folder, neuronut-motor/,
ca update.py să o recunoască. Nu atinge licente.json.
"""
import json, os, sys, zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "motor")
SKIP_DIRS = {"__pycache__", ".git"}
SKIP_FILES = {".DS_Store"}

def build(zip_path):
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for dirpath, dirnames, filenames in os.walk(SRC):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
            rel_dir = os.path.relpath(dirpath, SRC)
            arc_dir = "neuronut-motor" if rel_dir == "." else "neuronut-motor/" + rel_dir.replace(os.sep, "/")
            z.write(dirpath, arc_dir + "/")
            for f in sorted(filenames):
                if f in SKIP_FILES or f.endswith(".pyc"):
                    continue
                z.write(os.path.join(dirpath, f), arc_dir + "/" + f)

def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("beta", "stabil"):
        sys.exit(__doc__)
    canal, notes = sys.argv[1], sys.argv[2].strip()
    version = open(os.path.join(SRC, "VERSION")).read().strip()
    zip_name = "neuronut-motor-beta.zip" if canal == "beta" else "neuronut-motor.zip"
    manifest = "versiune-beta.json" if canal == "beta" else "versiune.json"
    build(os.path.join(ROOT, zip_name))
    m = {"version": version,
         "zip_url": "https://raw.githubusercontent.com/andronacheellena-debug/neuronut-releases/main/" + zip_name,
         "notes": notes}
    json.dump(m, open(os.path.join(ROOT, manifest), "w"), ensure_ascii=False)
    print(f"{canal}: {zip_name} + {manifest} -> {version}")

if __name__ == "__main__":
    main()
