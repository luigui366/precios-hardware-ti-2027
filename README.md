# Evolución de Precios de Hardware (2018–2026) — Planificación TI 2027

Proyecto final del curso **Fundamentos de Ciencia de Datos (ISIL 2026-20)**.

## Enlaces del proyecto
- **Página web publicada (GitHub Pages):** https://luigui366.github.io/precios-hardware-ti-2027/
- **Repositorio de GitHub:** https://github.com/luigui366/precios-hardware-ti-2027

---

## Pregunta principal
¿Cómo han variado los precios de memorias RAM, CPUs, aceleradores de IA y hardware compacto por capacidad de memoria desde la etapa prepandemia hasta el boom reciente de la Inteligencia Artificial (2018–2026), y qué referencias aporta esta evolución a un **Gerente de TI** para planificar compras de equipos en **2027**?

## Fuentes de datos (Kaggle)
1. **Memorias RAM (1957–2024):** [excel007/memory-prices-1957-2024](https://www.kaggle.com/datasets/excel007/memory-prices-1957-2024) (CC0-1.0)
2. **CPUs Intel de consumo (1971–2024):** [basselashraf/intel-consumer-cpu-performance](https://www.kaggle.com/datasets/basselashraf/intel-consumer-cpu-performance) (CC BY 4.0)
3. **Aceleradores y GPUs de IA (2008–2026):** [haileycheng/ai-compute-data-centers-gpus-chips](https://www.kaggle.com/datasets/haileycheng/ai-compute-data-centers-gpus-chips) (CC BY 4.0)
4. **Hardware SBC por capacidad de RAM (2012–2026):** [philippschweizer/raspberry-pi-prices-and-lifecycle](https://www.kaggle.com/datasets/philippschweizer/raspberry-pi-prices-and-lifecycle) (CC BY 4.0)

## Limpieza de datos (registros antes y después)
| Dataset | Registros originales (`data/raw/`) | Registros válidos totales | Periodo de estudio 2018+ (`data/clean/`) |
| --- | ---: | ---: | ---: |
| `memory_prices.csv` (RAM) | 416 | 416 | **66** |
| `intel_consumer_cpu_performance.csv` (CPUs Intel) | 30 | 30 | **10** |
| `ml_hardware.csv` (GPUs / Aceleradores IA) | 183 | 60 | **33** |
| `prices.csv` (Placas SBC por RAM) | 136 | 108 | **66** |

## Hallazgos principales
- **Memorias RAM (2018–2024):** El costo unitario mediano bajó **-64.3%** (de **$4.37/GB** en prepandemia a **$1.56/GB** en 2023–2024), estabilizándose cerca de $1.61/GB en 2024.
- **CPUs Intel (2018–2024):** El precio de lanzamiento mediano subió **+20.7%** (**$488 → $589**), mientras que el rendimiento por dólar aumentó **+172.6%** (**38.11 → 103.90 PassMark/USD**).
- **Aceleradores de IA Data Center (2018–2026):** La mediana de lanzamiento subió **+85.5%** (**$11,458 → $21,250**), llegando hasta **$43,000** (NVIDIA GB300).
- **Choque reciente de memoria (2025–2026):** En placas con RAM integrada, las variantes de 1 GB se mantuvieron en **$35**, mientras la Raspberry Pi 4 de 8 GB subió **+120.0%** (**$75 → $165**) y la CM5 de 16 GB alcanzó **$375** en noviembre de 2026.

## Estructura del repositorio
```text
data/raw/        CSVs originales descargados desde Kaggle (sin modificar)
data/clean/      CSVs limpios generados por analysis/02_limpiar_datos.py
analysis/        Scripts en Python (descarga, limpieza, estadísticas y gráficos)
outputs/         Tablas CSV/JSON y 4 visualizaciones PNG generadas por código
docs/            Página web estática (index.html + assets/) publicada en GitHub Pages
```

## Cómo ejecutar el análisis
```bash
pip install -r requirements.txt
python analysis/01_descargar_datos.py
python analysis/02_limpiar_datos.py
python analysis/03_analizar_y_graficar.py
```

## Tecnologías y herramientas utilizadas
- **Lenguaje y librerías:** Python 3.15, `pandas`, `matplotlib`, `seaborn`, `kaggle`, `kagglehub`
- **Asistente y skill:** Antigravity + skill `inicia-tu-proyecto-datos`
