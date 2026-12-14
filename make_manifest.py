import hashlib, json, os

PACK_DIR = "files"
STRICT_DIRS = ["mods"]   # папки с точной синхронизацией; можно добавить "config"

files = []
for dirpath, _, names in os.walk(PACK_DIR):
    for name in sorted(names):
        full = os.path.join(dirpath, name)
        rel = os.path.relpath(full, PACK_DIR).replace("\\", "/")
        with open(full, "rb") as f:
            digest = hashlib.sha1(f.read()).hexdigest()
        files.append({
            "path": rel,
            "sha1": digest,
            "size": os.path.getsize(full),
            "sync": rel.split("/")[0] in STRICT_DIRS,
        })

with open("manifest.json", "w", encoding="utf-8") as f:
    json.dump({"strict_dirs": STRICT_DIRS, "files": files}, f, ensure_ascii=False, indent=1)

print("Готово, файлов в сборке:", len(files))
