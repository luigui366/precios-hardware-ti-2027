"""Limpia los 4 datasets de Kaggle en data/raw/ y guarda versiones limpias en data/clean/."""

from pathlib import Path
import re
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "clean"
OUTPUTS_DIR = BASE_DIR / "outputs"


def assign_stage(year: int) -> str:
    """Clasifica el anio en etapas comparables: Prepandemia, Pandemia y Boom IA."""
    if year <= 2019:
        return "1. Prepandemia (2018-2019)"
    if year <= 2022:
        return "2. Pandemia (2020-2022)"
    return "3. Boom IA (2023-2026)"


def clean_ram(summary_rows: list[dict]) -> pd.DataFrame:
    """Limpia el dataset historico de precios de RAM (1957-2024) y filtra 2018-2024."""
    src = RAW_DIR / "ram_memory_prices" / "memory_prices.csv"
    df_raw = pd.read_csv(src)
    n_raw = len(df_raw)

    df = df_raw.copy()
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["Size in Kbyte"] = pd.to_numeric(df["Size in Kbyte"], errors="coerce")
    df["Cost in USD"] = pd.to_numeric(df["Cost in USD"], errors="coerce")

    df = df.dropna(subset=["year", "Size in Kbyte", "Cost in USD"])
    df = df[(df["Size in Kbyte"] > 0) & (df["Cost in USD"] > 0)].copy()
    df["year"] = df["year"].astype(int)

    # Normalizar fecha cuando day_month existe (ej. 'Jul28')
    dm = df["day_month"].fillna("Jan01").astype(str).str.strip()
    df["date"] = pd.to_datetime(
        df["year"].astype(str) + "-" + dm, format="%Y-%b%d", errors="coerce"
    )
    df["date"] = df["date"].fillna(pd.to_datetime(df["year"].astype(str) + "-01-01"))

    df["size_gb"] = df["Size in Kbyte"] / (1024 * 1024)
    df["usd_per_gb"] = df["Cost in USD"] / df["size_gb"]
    df["ddr_type"] = (
        df["Memory Type"]
        .fillna("Sin especificar")
        .astype(str)
        .str.extract(r"(DDR\dL?)", expand=False)
        .fillna("Otro")
    )

    df = df.drop_duplicates(subset=["year", "day_month", "Company", "Size in Kbyte", "Cost in USD", "Memory Type"])

    df_period = df[df["year"] >= 2018].copy()
    df_period["etapa"] = df_period["year"].apply(assign_stage)
    df_period = df_period.sort_values("date").reset_index(drop=True)

    df_period.to_csv(CLEAN_DIR / "ram_clean_2018_2024.csv", index=False)
    summary_rows.append({
        "dataset": "Memorias RAM (memory_prices.csv)",
        "registros_antes": n_raw,
        "registros_validos_totales": len(df),
        "registros_despues_periodo_2018_plus": len(df_period),
        "duplicados_eliminados": int(df_raw.duplicated().sum()),
        "reglas_aplicadas": "Conversion de tipos (year, Kbyte, USD), estandarizacion de fecha, calculo de size_gb y usd_per_gb, extraccion DDR, filtro >= 2018.",
    })
    return df_period


def clean_cpu(summary_rows: list[dict]) -> pd.DataFrame:
    """Limpia el dataset de rendimiento y precio de lanzamiento de CPUs Intel."""
    src = RAW_DIR / "intel_cpu_performance" / "intel_consumer_cpu_performance.csv"
    df_raw = pd.read_csv(src)
    n_raw = len(df_raw)

    df = df_raw.copy()
    df["launch_date"] = pd.to_datetime(df["launch_date"], errors="coerce")
    for col in ["launch_year", "launch_price_usd", "cores_total", "passmark_cpu_mark", "passmark_per_dollar"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["processor_name", "launch_year", "launch_price_usd"])
    df = df[df["launch_price_usd"] > 0].copy()
    df["launch_year"] = df["launch_year"].astype(int)

    before_dedup = len(df)
    df = df.drop_duplicates(subset=["processor_name"]).copy()
    dups_removed = before_dedup - len(df)

    df_period = df[df["launch_year"] >= 2018].copy()
    df_period["etapa"] = df_period["launch_year"].apply(assign_stage)
    df_period = df_period.sort_values(["launch_year", "launch_date"]).reset_index(drop=True)

    df_period.to_csv(CLEAN_DIR / "cpu_intel_clean_2018_2024.csv", index=False)
    summary_rows.append({
        "dataset": "CPUs Intel (intel_consumer_cpu_performance.csv)",
        "registros_antes": n_raw,
        "registros_validos_totales": len(df),
        "registros_despues_periodo_2018_plus": len(df_period),
        "duplicados_eliminados": dups_removed,
        "reglas_aplicadas": "Parseo de launch_date a datetime, validacion numerica de precio y PassMark, deduplicacion por processor_name, filtro >= 2018.",
    })
    return df_period


def clean_ai_hardware(summary_rows: list[dict]) -> pd.DataFrame:
    """Limpia el dataset de aceleradores/GPUs de IA con precio de lanzamiento (2018-2026)."""
    src = RAW_DIR / "ai_compute_hardware" / "ml_hardware.csv"
    df_raw = pd.read_csv(src)
    n_raw = len(df_raw)

    df = df_raw.copy()
    df["release_date"] = pd.to_datetime(df["Release date"], errors="coerce")
    df["release_price_usd"] = pd.to_numeric(df["Release price (USD)"], errors="coerce")
    df["memory_bytes"] = pd.to_numeric(df["Memory (bytes)"], errors="coerce")

    df = df.dropna(subset=["Hardware name", "release_date", "release_price_usd"]).copy()
    df = df[df["release_price_usd"] > 0].copy()
    df["year"] = df["release_date"].dt.year.astype(int)
    df["memory_gb"] = df["memory_bytes"] / 1e9
    df["segmento"] = df["Hardware name"].apply(
        lambda x: "Consumo / Workstation"
        if any(k in str(x) for k in ["GeForce", "Radeon RX", "Quadro", "RTX A", "RTX 6000", "RTX Pro"])
        else "Data Center / IA"
    )

    before_dedup = len(df)
    df = df.drop_duplicates(subset=["Hardware name"]).copy()
    dups_removed = before_dedup - len(df)

    df_period = df[df["year"] >= 2018].copy()
    df_period["etapa"] = df_period["year"].apply(assign_stage)
    df_period = df_period.sort_values("release_date").reset_index(drop=True)

    cols = [
        "Hardware name", "Manufacturer", "Type", "segmento", "release_date",
        "year", "etapa", "release_price_usd", "memory_gb", "TDP (W)",
    ]
    df_period = df_period[cols]
    df_period.to_csv(CLEAN_DIR / "ai_hardware_clean_2018_2026.csv", index=False)
    summary_rows.append({
        "dataset": "Aceleradores y GPUs IA (ml_hardware.csv)",
        "registros_antes": n_raw,
        "registros_validos_totales": len(df),
        "registros_despues_periodo_2018_plus": len(df_period),
        "duplicados_eliminados": dups_removed,
        "reglas_aplicadas": "Eliminacion de 123 filas sin Release price (USD) o fecha, parseo de fecha, conversion de memoria a GB, clasificacion por segmento, filtro >= 2018.",
    })
    return df_period


def clean_raspberry_pi(summary_rows: list[dict]) -> pd.DataFrame:
    """Limpia los precios historicos de hardware embebido con variantes de RAM (2012-2026)."""
    src = RAW_DIR / "raspberry_pi_prices" / "prices.csv"
    df_raw = pd.read_csv(src)
    n_raw = len(df_raw)

    df = df_raw.copy()
    # Normalizar fechas mixtas YYYY-MM y YYYY-MM-DD
    df["date_str"] = df["date"].astype(str).str.strip().apply(
        lambda s: f"{s}-01" if re.fullmatch(r"\d{4}-\d{2}", s) else s
    )
    df["date_dt"] = pd.to_datetime(df["date_str"], errors="coerce")
    df["usd"] = pd.to_numeric(df["usd"], errors="coerce")
    df["delta_usd"] = pd.to_numeric(df["delta_usd"], errors="coerce")

    df = df.dropna(subset=["date_dt", "usd"]).copy()
    df = df[df["usd"] > 0].copy()
    df["year"] = df["date_dt"].dt.year.astype(int)

    # Extraer capacidad de RAM en GB excluyendo capacidades de almacenamiento eMMC (ej. '16GB eMMC')
    ram_matches = df["variant"].astype(str).str.extract(r"(?:^|\()(\d+)\s*GB(?!\s*eMMC)")
    df["ram_gb"] = pd.to_numeric(ram_matches[0], errors="coerce")

    before_dedup = len(df)
    df = df.drop_duplicates(subset=["product_id", "date_str", "variant", "event", "usd"]).copy()
    dups_removed = before_dedup - len(df)

    df_period = df[(df["year"] >= 2018) & (df["ram_gb"].notna())].copy()
    df_period["etapa"] = df_period["year"].apply(assign_stage)
    df_period = df_period.sort_values("date_dt").reset_index(drop=True)

    cols = [
        "product_id", "product", "family", "date_dt", "year", "etapa",
        "variant", "ram_gb", "usd", "delta_usd", "event", "verified",
    ]
    df_period = df_period[cols]
    df_period.to_csv(CLEAN_DIR / "sbc_ram_prices_clean_2018_2026.csv", index=False)
    summary_rows.append({
        "dataset": "Placas SBC por capacidad RAM (prices.csv)",
        "registros_antes": n_raw,
        "registros_validos_totales": len(df),
        "registros_despues_periodo_2018_plus": len(df_period),
        "duplicados_eliminados": dups_removed,
        "reglas_aplicadas": "Estandarizacion de fechas YYYY-MM a YYYY-MM-01, descarte de filas sin precio listado en USD, extraccion de ram_gb, filtro >= 2018 con RAM especificada.",
    })
    return df_period


def main() -> None:
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    summary_rows: list[dict] = []
    clean_ram(summary_rows)
    clean_cpu(summary_rows)
    clean_ai_hardware(summary_rows)
    clean_raspberry_pi(summary_rows)

    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(OUTPUTS_DIR / "resumen_limpieza.csv", index=False)
    print("=== RESUMEN DE LIMPIEZA (ANTES Y DESPUES) ===")
    print(summary_df.to_string(index=False))


if __name__ == "__main__":
    main()
