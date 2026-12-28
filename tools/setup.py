import hashlib
import json
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

if sys.version_info < (3, 9):
    sys.exit("Python 3.9 or newer is required")

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent / ".toolchain"
DOWNLOADS = ROOT / "downloads"


def sha256(path):
    if not path.exists():
        return None
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def download(package):
    archive = DOWNLOADS / package["url"].rsplit("/", 1)[-1]
    if sha256(archive) != package["sha256"]:
        print(f"downloading {package['url']}", flush=True)
        with urllib.request.urlopen(package["url"]) as response:
            with archive.open("wb") as file:
                shutil.copyfileobj(response, file)
        if sha256(archive) != package["sha256"]:
            sys.exit(f"hash mismatch: {archive}")
    return archive


def unpack(archive, target, strip):
    staging = ROOT / f"{target.name}.tmp"
    for path in (staging, target):
        if path.exists():
            shutil.rmtree(path)
    shutil.unpack_archive(archive, staging)
    (next(staging.iterdir()) if strip else staging).rename(target)
    if staging.exists():
        staging.rmdir()


def install_msvc(script, pins):
    target = ROOT / "msvc"
    stamp = target / ".pin"
    pin = " ".join([sha256(script), pins["vs"], pins["toolset"], pins["sdk"]])
    label = f"msvc {pins['toolset']}, sdk {pins['sdk']}"
    if stamp.exists() and stamp.read_text() == pin:
        print(f"{label}: present")
        return
    if target.exists():
        shutil.rmtree(target)
    command = [sys.executable, "-I", str(script), "--vs", pins["vs"]]
    command += ["--msvc-version", pins["toolset"], "--sdk-version", pins["sdk"]]
    command.append("--accept-license")
    sys.stdout.flush()
    subprocess.run(command, cwd=ROOT, check=True)
    stamp.write_text(pin)
    print(f"{label}: installed")


DOWNLOADS.mkdir(parents=True, exist_ok=True)
manifest = json.loads((TOOLS / "toolchain.json").read_text())
portable_msvc = manifest.pop("portable-msvc")
msvc = manifest.pop("msvc")
for name, package in manifest.items():
    target = ROOT / name
    stamp = target / ".sha256"
    if stamp.exists() and stamp.read_text().strip() == package["sha256"]:
        print(f"{name} {package['version']}: present")
        continue
    unpack(download(package), target, package["strip"])
    stamp.write_text(package["sha256"])
    print(f"{name} {package['version']}: installed")
install_msvc(download(portable_msvc), msvc)
