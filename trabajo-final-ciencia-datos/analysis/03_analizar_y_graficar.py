"""Calcula estadisticas descriptivas, tablas comparativas y genera 4 visualizaciones en outputs/."""

import json
import shutil
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import pandas as pd
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "clean"
OUTPUTS_DIR = BASE_DIR / "outputs"
DOCS_ASSETS_DIR = BASE_DIR / "docs" / "assets"

sns.set_theme(style="whitegrid", context="notebook")
plt.rcParams["figure.dpi"] = 150
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["grid.color"] = "#E2E8F0"


def summarize_series(series: pd.Series, name: str, unidad: str) -> dict:
    """Devuelve estadisticas descriptivas estandar para una serie numerica."""
    s = series.dropna()
    return {
        "indicador": name,
        "unidad": unidad,
        "n": int(len(s)),
        "media": round(float(s.mean()), 2),
        "mediana": round(float(s.median()), 2),
        "desv_est": round(float(s.std(ddof=1)) if len(s) > 1 else 0.0, 2),
        "q1": round(float(s.quantile(0.25)), 2),
        "q3": round(float(s.quantile(0.75)), 2),
        "minimo": round(float(s.min()), 2),
        "maximo": round(float(s.max()), 2),
    }


def build_stage_comparison(
    ram: pd.DataFrame, cpu: pd.DataFrame, gpu: pd.DataFrame, sbc: pd.DataFrame
) -> pd.DataFrame:
    """Calcula estadisticas por etapa (Prepandemia, Pandemia, Boom IA) para cada categoria."""
    rows = []

    for etapa, grp in ram.groupby("etapa"):
        rows.append({
            "componente": "Memorias RAM (USD/GB)",
            "etapa": etapa,
            "n": int(len(grp)),
            "media": round(float(grp["usd_per_gb"].mean()), 2),
            "mediana": round(float(grp["usd_per_gb"].median()), 2),
            "minimo": round(float(grp["usd_per_gb"].min()), 2),
            "maximo": round(float(grp["usd_per_gb"].max()), 2),
        })

    for etapa, grp in cpu.groupby("etapa"):
        rows.append({
            "componente": "CPUs Intel Consumo (USD lanzamiento)",
            "etapa": etapa,
            "n": int(len(grp)),
            "media": round(float(grp["launch_price_usd"].mean()), 2),
            "mediana": round(float(grp["launch_price_usd"].median()), 2),
            "minimo": round(float(grp["launch_price_usd"].min()), 2),
            "maximo": round(float(grp["launch_price_usd"].max()), 2),
        })

    dc_gpu = gpu[gpu["segmento"] == "Data Center / IA"]
    for etapa, grp in dc_gpu.groupby("etapa"):
        rows.append({
            "componente": "Aceleradores IA Data Center (USD)",
            "etapa": etapa,
            "n": int(len(grp)),
            "media": round(float(grp["release_price_usd"].mean()), 2),
            "mediana": round(float(grp["release_price_usd"].median()), 2),
            "minimo": round(float(grp["release_price_usd"].min()), 2),
            "maximo": round(float(grp["release_price_usd"].max()), 2),
        })

    ws_gpu = gpu[gpu["segmento"] == "Consumo / Workstation"]
    for etapa, grp in ws_gpu.groupby("etapa"):
        rows.append({
            "componente": "GPUs Workstation/Consumo (USD)",
            "etapa": etapa,
            "n": int(len(grp)),
            "media": round(float(grp["release_price_usd"].mean()), 2),
            "mediana": round(float(grp["release_price_usd"].median()), 2),
            "minimo": round(float(grp["release_price_usd"].min()), 2),
            "maximo": round(float(grp["release_price_usd"].max()), 2),
        })

    sbc_8_16 = sbc[sbc["ram_gb"].isin([8, 16])]
    for etapa, grp in sbc_8_16.groupby("etapa"):
        rows.append({
            "componente": "Hardware SBC 8GB-16GB RAM (USD)",
            "etapa": etapa,
            "n": int(len(grp)),
            "media": round(float(grp["usd"].mean()), 2),
            "mediana": round(float(grp["usd"].median()), 2),
            "minimo": round(float(grp["usd"].min()), 2),
            "maximo": round(float(grp["usd"].max()), 2),
        })

    df_comp = pd.DataFrame(rows)
    return df_comp


def plot_fig1_ram(ram: pd.DataFrame) -> None:
    """Grafico 1: Evolucion del precio por GB de Memorias RAM (2018-2024)."""
    fig, ax = plt.subplots(figsize=(10, 5.4))

    # Bandas de etapas
    ax.axvspan(pd.Timestamp("2018-01-01"), pd.Timestamp("2019-12-31"), color="#E0F2FE", alpha=0.55, label="Prepandemia (2018-2019)")
    ax.axvspan(pd.Timestamp("2020-01-01"), pd.Timestamp("2022-12-31"), color="#FEF3C7", alpha=0.45, label="Pandemia (2020-2022)")
    ax.axvspan(pd.Timestamp("2023-01-01"), pd.Timestamp("2024-09-01"), color="#FCE7F3", alpha=0.45, label="Inicio Boom IA (2023-2024)")

    ram_plot = ram.copy()
    ram_plot["tipo_simple"] = ram_plot["ddr_type"].replace({"DDR3L": "DDR3 / DDR3L", "DDR3": "DDR3 / DDR3L"})

    palette = {"DDR3 / DDR3L": "#64748B", "DDR4": "#0284C7"}
    for tipo, grp in ram_plot.groupby("tipo_simple"):
        ax.scatter(grp["date"], grp["usd_per_gb"], color=palette.get(tipo, "#334155"), alpha=0.75, s=45, label=f"Registros {tipo}")

    annual = ram_plot.groupby("year").agg(
        date=("date", "median"),
        mediana=("usd_per_gb", "median"),
    ).reset_index()
    ax.plot(annual["date"], annual["mediana"], color="#0F172A", linewidth=2.4, marker="o", label="Mediana anual (USD/GB)")

    for _, row in annual.iterrows():
        ax.annotate(
            f"${row['mediana']:.2f}",
            (row["date"], row["mediana"]),
            textcoords="offset points",
            xytext=(0, 9),
            ha="center",
            fontsize=8.5,
            fontweight="bold",
            color="#0F172A",
        )

    ax.set_title("Memorias RAM (Retail EE. UU.): Caida de USD/GB desde Prepandemia hasta 2024", fontsize=12.5, fontweight="bold", pad=12)
    ax.set_xlabel("Fecha de registro (2018 - julio 2024)")
    ax.set_ylabel("Precio unitario de memoria (USD por GB)")
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:.2f}"))
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.set_ylim(0, 8.8)
    ax.legend(loc="upper right", fontsize=8.2, ncol=2, frameon=True, facecolor="white")
    fig.text(0.01, 0.01, "Fuente: Kaggle - Memory Prices 1957 - 2024 (excel007 / NewEgg.com, n = 66 registros 2018-2024).", fontsize=8, color="#475569")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(OUTPUTS_DIR / "fig1_ram_usd_por_gb_2018_2024.png", dpi=180)
    plt.close(fig)


def plot_fig2_cpu(cpu: pd.DataFrame) -> None:
    """Grafico 2: CPUs Intel (2018-2024) - Precio de lanzamiento vs Rendimiento por dolar."""
    cpu_sorted = cpu.sort_values(["launch_year", "launch_price_usd"]).reset_index(drop=True)
    labels = [f"{r['processor_name'].replace('Intel ', '')}\n({r['launch_year']})" for _, r in cpu_sorted.iterrows()]
    x = range(len(cpu_sorted))

    fig, ax1 = plt.subplots(figsize=(11.2, 5.6))
    bars = ax1.bar(x, cpu_sorted["launch_price_usd"], color="#3B82F6", alpha=0.82, width=0.58, label="Precio de lanzamiento (USD)")
    ax1.set_ylabel("Precio de lanzamiento MSRP (USD)", color="#1D4ED8", fontweight="bold")
    ax1.tick_params(axis="y", labelcolor="#1D4ED8")
    ax1.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
    ax1.set_ylim(0, 760)

    for bar, val in zip(bars, cpu_sorted["launch_price_usd"]):
        ax1.text(bar.get_x() + bar.get_width() / 2, 42, f"${val:.0f}", ha="center", va="bottom", fontsize=8.5, color="white", fontweight="bold")

    ax2 = ax1.twinx()
    ax2.plot(x, cpu_sorted["passmark_per_dollar"], color="#DC2626", marker="o", linewidth=2.3, markersize=6, label="Rendimiento por dolar (PassMark / USD)")
    ax2.set_ylabel("Rendimiento por dolar (PassMark / USD)", color="#B91C1C", fontweight="bold")
    ax2.tick_params(axis="y", labelcolor="#B91C1C")
    ax2.set_ylim(0, 150)
    ax2.grid(False)

    for xi, val in zip(x, cpu_sorted["passmark_per_dollar"]):
        ax2.annotate(f"{val:.1f}", (xi, val), textcoords="offset points", xytext=(0, 9), ha="center", fontsize=8.2, color="#991B1B", fontweight="bold", bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.8))

    ax1.set_xticks(list(x))
    ax1.set_xticklabels(labels, fontsize=8, rotation=20, ha="right")
    ax1.set_title("CPUs Intel (2018-2024): Precio de lanzamiento moderado frente a fuerte alza en rendimiento/dolar", fontsize=12, fontweight="bold", pad=12)

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", fontsize=8.5, frameon=True, facecolor="white")

    fig.text(0.01, 0.01, "Fuente: Kaggle - Intel Consumer CPU Performance (basselashraf, n = 10 CPUs lanzados entre 2018 y 2024).", fontsize=8, color="#475569")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(OUTPUTS_DIR / "fig2_cpu_precio_vs_rendimiento_2018_2024.png", dpi=180)
    plt.close(fig)


def plot_fig3_ai_hardware(gpu: pd.DataFrame) -> None:
    """Grafico 3: Precios de lanzamiento de GPUs y aceleradores IA (2018-2026)."""
    fig, ax = plt.subplots(figsize=(10.5, 5.6))

    palette = {"Data Center / IA": "#7C3AED", "Consumo / Workstation": "#0D9488"}
    for seg, grp in gpu.groupby("segmento"):
        ax.scatter(
            grp["release_date"],
            grp["release_price_usd"],
            color=palette[seg],
            s=75,
            alpha=0.88,
            edgecolors="white",
            linewidth=0.8,
            label=seg,
        )

    # Anotar modelos emblematicos sin saturar
    destacados = [
        "NVIDIA GeForce RTX 2080 Ti 11GB",
        "NVIDIA Tesla V100 PCIe 32 GB",
        "NVIDIA A100 SXM4 40 GB",
        "NVIDIA H100 SXM5 80GB",
        "NVIDIA GeForce RTX 4090",
        "NVIDIA H200 SXM",
        "NVIDIA GB200",
        "NVIDIA GB300 (Blackwell Ultra)",
        "NVIDIA RTX Pro 6000 Blackwell",
        "Google TPU v8i",
    ]
    offsets = {
        "NVIDIA GeForce RTX 2080 Ti 11GB": (6, -12),
        "NVIDIA Tesla V100 PCIe 32 GB": (6, 6),
        "NVIDIA A100 SXM4 40 GB": (6, 6),
        "NVIDIA H100 SXM5 80GB": (-12, 8),
        "NVIDIA GeForce RTX 4090": (6, -12),
        "NVIDIA H200 SXM": (-25, 9),
        "NVIDIA GB200": (-95, -2),
        "NVIDIA GB300 (Blackwell Ultra)": (-115, 0),
        "NVIDIA RTX Pro 6000 Blackwell": (-90, -18),
        "Google TPU v8i": (-115, 8),
    }
    for _, row in gpu[gpu["Hardware name"].isin(destacados)].iterrows():
        short_name = (
            row["Hardware name"]
            .replace("NVIDIA GeForce ", "")
            .replace("NVIDIA Tesla ", "")
            .replace("NVIDIA ", "")
            .replace(" PCIe 32 GB", "")
            .replace(" SXM4 40 GB", "")
            .replace(" SXM5 80GB", "")
            .replace(" (Blackwell Ultra)", "")
        )
        dx, dy = offsets.get(row["Hardware name"], (6, 6))
        ax.annotate(
            f"{short_name} (${row['release_price_usd']:,.0f})",
            (row["release_date"], row["release_price_usd"]),
            textcoords="offset points",
            xytext=(dx, dy),
            fontsize=7.8,
            color="#1E293B",
            fontweight="bold",
        )

    ax.axvspan(pd.Timestamp("2018-01-01"), pd.Timestamp("2019-12-31"), color="#E0F2FE", alpha=0.45)
    ax.axvspan(pd.Timestamp("2020-01-01"), pd.Timestamp("2022-12-31"), color="#FEF3C7", alpha=0.35)
    ax.axvspan(pd.Timestamp("2023-01-01"), pd.Timestamp("2026-12-31"), color="#FCE7F3", alpha=0.4)

    ax.set_title("Aceleradores y GPUs (2018-2026): Escalamiento de precios en el Boom de la IA", fontsize=12.5, fontweight="bold", pad=12)
    ax.set_xlabel("Fecha de lanzamiento (2018 - 2026)")
    ax.set_ylabel("Precio de lanzamiento (USD)")
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
    ax.set_ylim(-1500, 48000)
    ax.set_xlim(pd.Timestamp("2017-10-01"), pd.Timestamp("2027-02-01"))
    ax.legend(loc="upper left", fontsize=9, frameon=True, facecolor="white")

    fig.text(0.01, 0.01, "Fuente: Kaggle - AI Compute: Data Centers, GPUs and Chips / ml_hardware.csv (haileycheng, n = 33 con precio entre 2018 y 2026).", fontsize=8, color="#475569")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(OUTPUTS_DIR / "fig3_aceleradores_ia_precios_2018_2026.png", dpi=180)
    plt.close(fig)


def plot_fig4_sbc_ram_2026(sbc: pd.DataFrame) -> None:
    """Grafico 4: Alzas de 2025-2026 en hardware compacto segun capacidad de RAM (1GB a 16GB)."""
    fig, ax = plt.subplots(figsize=(10.5, 5.5))

    # Seleccionar productos representativos con historial claro de precio listado en USD
    pi4 = sbc[sbc["product"] == "Raspberry Pi 4 Model B"].copy()
    cm5 = sbc[(sbc["product"] == "Compute Module 5 (incl. CM5 Lite)") & (sbc["variant"].str.contains("Lite, no wireless"))].copy()

    # Serie Pi 4 por capacidad de RAM
    colors_pi4 = {1.0: "#64748B", 2.0: "#0EA5E9", 4.0: "#F59E0B", 8.0: "#EF4444"}
    for ram_val in [1.0, 2.0, 4.0, 8.0]:
        sub = pi4[pi4["ram_gb"] == ram_val].sort_values("date_dt")
        if not sub.empty:
            ax.plot(
                sub["date_dt"],
                sub["usd"],
                marker="o",
                linewidth=2.1,
                color=colors_pi4[ram_val],
                label=f"Raspberry Pi 4 ({int(ram_val)} GB RAM)",
            )
            last = sub.iloc[-1]
            price_txt = f"${last['usd']:.2f}" if (last["usd"] % 1) != 0 else f"${last['usd']:.0f}"
            ax.annotate(
                f"Pi 4 {int(ram_val)}GB: {price_txt}",
                (last["date_dt"], last["usd"]),
                textcoords="offset points",
                xytext=(6, 0),
                va="center",
                fontsize=8,
                fontweight="bold",
                color=colors_pi4[ram_val],
            )

    # Serie CM5 Lite 16GB para mostrar el salto 2025-2026 en 16GB
    cm5_16 = cm5[cm5["ram_gb"] == 16.0].sort_values("date_dt")
    if not cm5_16.empty:
        ax.scatter(cm5_16["date_dt"], cm5_16["usd"], color="#7C3AED", s=95, marker="D", zorder=5, label="Compute Module 5 Lite (16 GB RAM, nov 2026)")
        for _, r in cm5_16.iterrows():
            ax.annotate(
                f"CM5 16GB (nov 2026): ${r['usd']:.0f}",
                (r["date_dt"], r["usd"]),
                textcoords="offset points",
                xytext=(-130, 8),
                fontsize=8.3,
                fontweight="bold",
                color="#6D28D9",
            )

    ax.axvspan(pd.Timestamp("2025-01-01"), pd.Timestamp("2026-12-31"), color="#FEE2E2", alpha=0.4, label="Shock de precios 2025-2026")
    ax.set_title("Choque de precios 2025-2026 por capacidad de RAM (Hardware SBC, 2019-2026)", fontsize=12.5, fontweight="bold", pad=12)
    ax.set_xlabel("Fecha de lista oficial (2019 - noviembre 2026)")
    ax.set_ylabel("Precio oficial de lista (USD)")
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
    ax.set_xlim(pd.Timestamp("2019-01-01"), pd.Timestamp("2027-07-01"))
    ax.set_ylim(0, 420)
    ax.legend(loc="upper left", fontsize=8.3, frameon=True, facecolor="white")

    fig.text(0.01, 0.01, "Fuente: Kaggle - Raspberry Pi Prices and Lifecycle 2012-2026 (philippschweizer, n = 69 registros 2018-2026).", fontsize=8, color="#475569")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(OUTPUTS_DIR / "fig4_impacto_ram_2025_2026_sbc.png", dpi=180)
    plt.close(fig)


def main() -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    ram = pd.read_csv(CLEAN_DIR / "ram_clean_2018_2024.csv", parse_dates=["date"])
    cpu = pd.read_csv(CLEAN_DIR / "cpu_intel_clean_2018_2024.csv", parse_dates=["launch_date"])
    gpu = pd.read_csv(CLEAN_DIR / "ai_hardware_clean_2018_2026.csv", parse_dates=["release_date"])
    sbc = pd.read_csv(CLEAN_DIR / "sbc_ram_prices_clean_2018_2026.csv", parse_dates=["date_dt"])

    # 1. Estadisticas descriptivas globales
    stats_list = [
        summarize_series(ram["usd_per_gb"], "Memorias RAM (2018-2024)", "USD por GB"),
        summarize_series(cpu["launch_price_usd"], "CPUs Intel Consumo (2018-2024)", "USD lanzamiento"),
        summarize_series(cpu["passmark_per_dollar"], "CPUs Intel Eficiencia (2018-2024)", "PassMark / USD"),
        summarize_series(gpu[gpu["segmento"] == "Data Center / IA"]["release_price_usd"], "Aceleradores IA Data Center (2018-2026)", "USD lanzamiento"),
        summarize_series(gpu[gpu["segmento"] == "Consumo / Workstation"]["release_price_usd"], "GPUs Consumo/Workstation (2018-2026)", "USD lanzamiento"),
        summarize_series(sbc[sbc["ram_gb"] >= 4]["usd"], "Placas SBC >=4GB RAM (2018-2026)", "USD lista"),
    ]
    stats_df = pd.DataFrame(stats_list)
    stats_df.to_csv(OUTPUTS_DIR / "estadisticas_descriptivas.csv", index=False)

    # 2. Comparacion por etapas
    stage_df = build_stage_comparison(ram, cpu, gpu, sbc)
    stage_df.to_csv(OUTPUTS_DIR / "comparacion_etapas.csv", index=False)

    # 3. KPIs clave para JSON y reporte (calculados directamente de los datos)
    ram_pre = float(ram[ram["etapa"] == "1. Prepandemia (2018-2019)"]["usd_per_gb"].median())
    ram_ai = float(ram[ram["etapa"] == "3. Boom IA (2023-2026)"]["usd_per_gb"].median())
    ram_pct = ((ram_ai - ram_pre) / ram_pre) * 100

    cpu_pre = float(cpu[cpu["etapa"] == "1. Prepandemia (2018-2019)"]["launch_price_usd"].median())
    cpu_ai = float(cpu[cpu["etapa"] == "3. Boom IA (2023-2026)"]["launch_price_usd"].median())
    cpu_pct = ((cpu_ai - cpu_pre) / cpu_pre) * 100
    cpu_perf_pre = float(cpu[cpu["etapa"] == "1. Prepandemia (2018-2019)"]["passmark_per_dollar"].median())
    cpu_perf_ai = float(cpu[cpu["etapa"] == "3. Boom IA (2023-2026)"]["passmark_per_dollar"].median())
    cpu_perf_pct = ((cpu_perf_ai - cpu_perf_pre) / cpu_perf_pre) * 100

    dc = gpu[gpu["segmento"] == "Data Center / IA"]
    dc_pre = float(dc[dc["etapa"] == "1. Prepandemia (2018-2019)"]["release_price_usd"].median())
    dc_ai = float(dc[dc["etapa"] == "3. Boom IA (2023-2026)"]["release_price_usd"].median())
    dc_pct = ((dc_ai - dc_pre) / dc_pre) * 100

    pi4_8gb = sbc[(sbc["product"] == "Raspberry Pi 4 Model B") & (sbc["ram_gb"] == 8.0)].sort_values("date_dt")
    pi4_8_ini = float(pi4_8gb.iloc[0]["usd"])
    pi4_8_fin = float(pi4_8gb.iloc[-1]["usd"])
    pi4_8_pct = ((pi4_8_fin - pi4_8_ini) / pi4_8_ini) * 100

    summary_json = {
        "ram_prepandemia_mediana_usd_gb": round(ram_pre, 2),
        "ram_boom_ia_2023_2024_mediana_usd_gb": round(ram_ai, 2),
        "ram_variacion_pct": round(ram_pct, 1),
        "cpu_prepandemia_mediana_usd": round(cpu_pre, 2),
        "cpu_boom_ia_mediana_usd": round(cpu_ai, 2),
        "cpu_precio_variacion_pct": round(cpu_pct, 1),
        "cpu_passmark_dolar_pre": round(cpu_perf_pre, 2),
        "cpu_passmark_dolar_ai": round(cpu_perf_ai, 2),
        "cpu_passmark_dolar_variacion_pct": round(cpu_perf_pct, 1),
        "gpu_dc_prepandemia_mediana_usd": round(dc_pre, 2),
        "gpu_dc_boom_ia_mediana_usd": round(dc_ai, 2),
        "gpu_dc_variacion_pct": round(dc_pct, 1),
        "sbc_pi4_8gb_inicial_usd": round(pi4_8_ini, 2),
        "sbc_pi4_8gb_2026_usd": round(pi4_8_fin, 2),
        "sbc_pi4_8gb_variacion_pct": round(pi4_8_pct, 1),
    }

    with open(OUTPUTS_DIR / "resumen_estadisticas.json", "w", encoding="utf-8") as f:
        json.dump(summary_json, f, indent=2, ensure_ascii=False)

    # Exportar JS con datos generados por Python para que docs/index.html funcione en HTTP y file://
    js_payload = (
        f"window.ESTADISTICAS_DESCRIPTIVAS = {stats_df.to_json(orient='records', force_ascii=False)};\n"
        f"window.COMPARACION_ETAPAS = {stage_df.to_json(orient='records', force_ascii=False)};\n"
    )
    (DOCS_ASSETS_DIR / "datos_web.js").write_text(js_payload, encoding="utf-8")

    # 4. Generar graficos
    plot_fig1_ram(ram)
    plot_fig2_cpu(cpu)
    plot_fig3_ai_hardware(gpu)
    plot_fig4_sbc_ram_2026(sbc)

    # Copiar graficos y json a docs/assets/ para despliegue estatico
    for p in OUTPUTS_DIR.glob("*.png"):
        shutil.copy2(p, DOCS_ASSETS_DIR / p.name)
    for p in OUTPUTS_DIR.glob("*.csv"):
        shutil.copy2(p, DOCS_ASSETS_DIR / p.name)
    shutil.copy2(OUTPUTS_DIR / "resumen_estadisticas.json", DOCS_ASSETS_DIR / "resumen_estadisticas.json")

    print("=== ESTADISTICAS DESCRIPTIVAS ===")
    print(stats_df.to_string(index=False))
    print("\n=== COMPARACION POR ETAPAS ===")
    print(stage_df.to_string(index=False))
    print("\n=== KPIs RESUMEN ===")
    print(json.dumps(summary_json, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
