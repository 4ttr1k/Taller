"""Extract and run the hotel application packaged in hotel-source.zip."""
from pathlib import Path
import os
import runpy
import shutil
import zipfile

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "hotel-source.zip"
RUNTIME = ROOT / "runtime"

if not ARCHIVE.is_file():
    raise SystemExit("No se encuentra hotel-source.zip junto a run.py")

if RUNTIME.exists():
    shutil.rmtree(RUNTIME)
RUNTIME.mkdir(parents=True, exist_ok=True)

with zipfile.ZipFile(ARCHIVE) as bundle:
    for member in bundle.infolist():
        target = (RUNTIME / member.filename).resolve()
        if not target.is_relative_to(RUNTIME.resolve()):
            raise SystemExit("El paquete contiene una ruta no permitida.")
    bundle.extractall(RUNTIME)

APP = RUNTIME / "deploypkg"
if not (APP / "server.py").is_file():
    raise SystemExit("El paquete no contiene el servidor del hotel.")

os.chdir(APP)
runpy.run_path(str(APP / "server.py"), run_name="__main__")
