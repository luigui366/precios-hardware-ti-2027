"""Descarga los datasets publicos seleccionados desde Kaggle hacia data/raw/."""

import os
import shutil
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

DATASETS = [
    {
        "slug": "excel007/memory-prices-1957-2024",
        "subdir": "ram_memory_prices",
        "keep_files": ["memory_prices.csv"],
    },
    {
        "slug": "basselashraf/intel-consumer-cpu-performance",
        "subdir": "intel_cpu_performance",
        "keep_files": ["intel_consumer_cpu_performance.csv"],
    },
    {
        "slug": "haileycheng/ai-compute-data-centers-gpus-chips",
        "subdir": "ai_compute_hardware",
        "keep_files": ["ml_hardware.csv"],
    },
    {
        "slug": "philippschweizer/raspberry-pi-prices-and-lifecycle",
        "subdir": "raspberry_pi_prices",
        "keep_files": ["prices.csv"],
    },
]


def find_kaggle_exe() -> str:
    """Ubica el ejecutable kaggle en PATH o en Scripts de Python."""
    exe = shutil.which("kaggle")
    if exe:
        return exe
    candidate = Path(r"C:\Users\Luigui\AppData\Local\Python\pythoncore-3.15-64\Scripts\kaggle.exe")
    if candidate.exists():
        return str(candidate)
    raise FileNotFoundError("No se encontro el ejecutable 'kaggle'. Verifica la instalacion.")


def download_all() -> None:
    """Descarga y extrae los CSV originales en data/raw/."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    kaggle_exe = find_kaggle_exe()

    for ds in DATASETS:
        target_dir = RAW_DIR / ds["subdir"]
        target_dir.mkdir(parents=True, exist_ok=True)
        tmp_dir = target_dir / "_tmp"
        if tmp_dir.exists():
            shutil.rmtree(tmp_dir)
        tmp_dir.mkdir(parents=True, exist_ok=True)

        print(f"Descargando {ds['slug']}...")
        cmd = [
            kaggle_exe,
            "datasets",
            "download",
            "-d",
            ds["slug"],
            "-p",
            str(tmp_dir),
            "--unzip",
        ]
        subprocess.run(cmd, check=True)

        for wanted in ds["keep_files"]:
            matches = list(tmp_dir.rglob(wanted))
            if not matches:
                raise FileNotFoundError(f"No se encontro {wanted} en {ds['slug']}")
            dest = target_dir / wanted
            shutil.copy2(matches[0], dest)
            print(f"  -> Guardado: {dest.relative_to(BASE_DIR)} ({dest.stat().st_size} bytes)")

        shutil.rmtree(tmp_dir)

    print("Descarga completada correctamente en data/raw/.")


if __name__ == "__main__":
    download_all()
