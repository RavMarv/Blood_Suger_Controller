from pathlib import Path

import mpy_cross

plant_dir = Path(__file__).resolve().parent.parent
source = Path("lib") / "microdot.py"

compiler = mpy_cross.run("-o", "microdot.mpy", str(source), cwd=plant_dir)
if compiler.wait() != 0:
    raise SystemExit("Microdot compilation failed.")
print("Built microdot.mpy beside main.py")
