import hashlib
import json
import sys
import tarfile
from pathlib import Path


def digest(f):
    h = hashlib.sha256()
    for block in iter(lambda: f.read(1024 * 1024), b""):
        h.update(block)
    return h.hexdigest()


for kind in ("analog", "digital"):
    path = Path(sys.argv[1]) / f"openic-{kind}-0.1.0.tar"
    with path.open("rb") as f:
        if digest(f) != Path(str(path) + ".sha256").read_text().split()[0]:
            raise ValueError(path)
    with tarfile.open(path) as t:
        manifest = json.load(t.extractfile("manifest.json"))[0]
        tags = {
            f"{prefix}/{kind}:0.1.0" for prefix in ("openiclab", "ghcr.io/openic-lab")
        }
        if not tags.intersection(manifest["RepoTags"]):
            raise ValueError(kind)
        for obj in [manifest["Config"], *manifest["Layers"]]:
            if digest(t.extractfile(obj)) != obj.split("/")[-1]:
                raise ValueError(obj)
        print("PASS", path, len(manifest["Layers"]), "layers")
