#!/usr/bin/env python3
"""Put a Sint.fyi model in your ComfyUI, in the right folder, checked against its sha256.

    python get.py                                        list the models
    python get.py big-cities                             what it is, its trigger, its files
    python get.py big-cities --base krea --comfy PATH    download it into that ComfyUI
    python get.py big-cities --prompts                   the prompts that made the samples

PATH is your ComfyUI folder (or set COMFYUI_PATH). No ComfyUI? Use --to FOLDER.
Python 3.8 or newer, nothing to install. MIT license, see LICENSE.md.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

CATALOG = "https://raw.githubusercontent.com/inhabitants/sint-models/main/models.json"
CHUNK = 1 << 20


def die(msg):
    sys.exit(msg)


def load():
    local = Path(__file__).resolve().parent / "models.json"
    if local.exists():
        return json.loads(local.read_text(encoding="utf-8"))["models"]
    with urllib.request.urlopen(CATALOG, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))["models"]


def squash(s):
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def short(m):
    """The name you type: "Krea 2 Big Cities" is big-cities."""
    name = re.sub(r"^(krea 2|moss)\s+", "", m["name"], flags=re.I)
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("'", "")).strip("-")


def find(models, query):
    q = squash(query)
    exact = [m for m in models if q in (squash(short(m)), squash(m["name"]))]
    if exact:
        return exact[0]
    hits = [m for m in models if q and q in squash(m["name"] + m["links"]["huggingface"])]
    if len(hits) == 1:
        return hits[0]
    if hits:
        die(f'"{query}" matches more than one: ' + ", ".join(short(m) for m in hits))
    die(f'No model called "{query}". Run python get.py to see the list.')


def listing(models):
    width = max(len(short(m)) for m in models)
    section = None
    for m in models:
        if m["section"] != section:
            section = m["section"]
            print(f"\n{section}")
        print(f"  {short(m):<{width}}  {m['summary']}")
    print("\npython get.py NAME shows the files. Add --comfy PATH to download.")


def size(f):
    return f"{f['mb']} MB" if f.get("mb") else "under 1 MB"


def card(m):
    print(f"\n{m['name']}: {m['summary']}")
    print(m["links"]["huggingface"])
    for t in m["triggers"]:
        print(f"  trigger  {t}")
    for i, f in enumerate(m["files"], 1):
        print(f"  file {i}   {f['file']}  ({f['runs_on']}, {f['version']}, {size(f)})")
    print(f"  license  {m['license']}")


def prompts(m):
    for i, s in enumerate([s for s in m["media"] if s.get("prompt")], 1):
        print(f"\n{i}. {s['prompt']}\n   {s['url']}")


def choose(m, base, picks):
    files = m["files"]
    if base:
        files = [f for f in files if squash(base) in squash(f["runs_on"])]
        if not files:
            die(f"{m['name']} runs on " + ", ".join(sorted({f['runs_on'] for f in m['files']})) + f', not "{base}".')
    if picks == "all":
        return files
    if picks:
        try:
            return [m["files"][n - 1] for n in map(int, picks.split(",")) if n > 0 or die("--file starts at 1.")]
        except (ValueError, IndexError):
            die(f"--file takes numbers from 1 to {len(m['files'])}, like 1 or 1,3, or the word all.")
    if len(files) == 1:
        return files
    card(m)
    die("\nMore than one file fits. Pick with --file 1 (or 1,3, or all).")


def comfy_root(path):
    root = Path(path).expanduser()
    for r in (root, root / "ComfyUI"):  # the Windows portable build keeps it one level down
        if (r / "models").is_dir():
            return r
    die(f"{root} has no models folder, so it does not look like a ComfyUI.")


def folder(m, f, root):
    if f["file"].endswith(".zip"):
        return root / "user" / "default" / "workflows" / "sint-fyi"
    return root / "models" / ("diffusion_models" if m["kind"] == "checkpoint" else "loras")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def fetch(url, part):
    """Download to a .part file, picking up where an interrupted one stopped."""
    have = part.stat().st_size if part.exists() else 0
    req = urllib.request.Request(url, headers={"Range": f"bytes={have}-"} if have else {})
    try:
        r = urllib.request.urlopen(req, timeout=60)
    except urllib.error.HTTPError as e:
        if e.code == 416:  # the .part is already whole
            return
        raise
    with r:
        if have and r.status != 206:
            have = 0
        total = have + int(r.headers.get("Content-Length") or 0)
        shown = -1
        with open(part, "ab" if have else "wb") as out:
            for block in iter(lambda: r.read(CHUNK), b""):
                out.write(block)
                have += len(block)
                pct = have * 100 // total if total else 0
                if pct != shown and sys.stdout.isatty():
                    shown = pct
                    print(f"\r  {pct:3d}%  {have >> 20} of {total >> 20} MB", end="", flush=True)
    if shown >= 0:
        print()


def unpack(zpath, dest):
    with zipfile.ZipFile(zpath) as z:
        for info in z.infolist():
            name = Path(info.filename).name  # flat on purpose: nothing lands outside dest
            if info.is_dir() or not name:
                continue
            target = dest / name
            data = z.read(info)
            if target.exists() and target.read_bytes() != data:
                print(f"  kept your {target.name}, it differs from ours")
                continue
            target.write_bytes(data)
            print(f"  {target}")


def get(m, f, dest):
    dest.mkdir(parents=True, exist_ok=True)
    final = dest / f["file"]
    print(f"\n{f['file']}  ({f['runs_on']}, {size(f)})")
    if final.exists():
        if sha256(final) != f["sha256"]:
            die(f"  {final} is already there and is not this file. Move it and run again.")
        print("  already there, checksum matches")
    else:
        part = final.with_name(final.name + ".part")
        try:
            fetch(f"{m['links']['huggingface']}/resolve/main/{f['file']}", part)
        except (OSError, urllib.error.URLError) as e:
            die(f"  download stopped: {e}\n  Run the same command to pick up where it stopped.")
        if sha256(part) != f["sha256"]:
            part.unlink()
            die("  the checksum does not match, so the file was thrown away. Run it again.")
        part.replace(final)
        print(f"  {final}\n  checksum matches")
    if f["file"].endswith(".zip"):
        unpack(final, dest)


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model", nargs="?", help="a name from the list, like big-cities")
    ap.add_argument("--base", help="the base model you run, like krea, moss, z-image")
    ap.add_argument("--file", help="file numbers, like 1 or 1,3, or all")
    ap.add_argument("--comfy", default=os.environ.get("COMFYUI_PATH"), help="your ComfyUI folder")
    ap.add_argument("--to", help="any folder, instead of a ComfyUI")
    ap.add_argument("--prompts", action="store_true", help="print the prompts of the samples")
    a = ap.parse_args()

    models = load()
    if not a.model:
        return listing(models)
    m = find(models, a.model)
    if a.prompts:
        return prompts(m)
    if not a.to and not a.comfy:
        card(m)
        return print("\nAdd --comfy PATH to download it.")
    root = None if a.to else comfy_root(a.comfy)
    for f in choose(m, a.base, a.file):
        get(m, f, Path(a.to).expanduser() if a.to else folder(m, f, root))
    if m["triggers"]:
        print("\n" + "\n".join(f"Trigger: {t}" for t in m["triggers"]))
    print(f"Strength, steps and samples: {m['links']['huggingface']}")


if __name__ == "__main__":
    main()
