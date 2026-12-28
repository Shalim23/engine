import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CMAKE = str(ROOT / ".toolchain" / "cmake" / "bin" / "cmake.exe")

for command in (
    [sys.executable, str(ROOT / "tools" / "setup.py")],
    [CMAKE, "--preset", "debug"],
    [CMAKE, "--build", "--preset", "debug"],
):
    if code := subprocess.call(command, cwd=ROOT):
        sys.exit(code)
