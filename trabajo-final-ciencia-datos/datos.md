# Datos del Proyecto

## Fecha de descarga y método
- **Fecha:** 2026-12-18
- **Método:** Descarga reproducible vía CLI oficial `kaggle` (`kaggle datasets download -d <slug> --unzip`) mediante `analysis/01_descargar_datos.py` hacia `data/raw/`.

## Fuentes públicas utilizadas (Kaggle)

| Dataset | Archivo en `data/raw/` | Licencia | Cobertura verificada |
| --- | --- | --- | --- |
| [Memory Prices 1957 - 2024](https://www.kaggle.com/datasets/excel007/memory-prices-1957-2024) (`excel007/memory-prices-1957-2024`) | `ram_memory_prices/memory_prices.csv` | CC0-1.0 | 1957 – julio 2024 (416 filas; 66 entre 2018 y 2024) |
| [Intel Consumer CPU Performance](https://www.kaggle.com/datasets/basselashraf/intel-consumer-cpu-performance) (`basselashraf/intel-consumer-cpu-performance`) | `intel_cpu_performance/intel_consumer_cpu_performance.csv` | CC BY 4.0 | 1971 – 2024 (30 filas; 10 entre 2018 y 2024) |
| [AI Compute: Data Centers, GPUs and Chips](https://www.kaggle.com/datasets/haileycheng/ai-compute-data-centers-gpus-chips) (`haileycheng/ai-compute-data-centers-gpus-chips`) | `ai_compute_hardware/ml_hardware.csv` | CC BY 4.0 | 2008 – 2026 (183 filas; 60 con precio; 33 entre 2018 y 2026) |
| [Raspberry Pi Prices and Lifecycle 2012-2026](https://www.kaggle.com/datasets/philippschweizer/raspberry-pi-prices-and-lifecycle) (`philippschweizer/raspberry-pi-prices-and-lifecycle`) | `raspberry_pi_prices/prices.csv` | CC BY 4.0 | 2012 – nov 2026 (136 filas; 108 con precio USD; 66 entre 2018 y 2026 con RAM especificada) |

## Diccionario de variables clave
1. **RAM (`ram_clean_2018_2024.csv`):**
   - `date` (`datetime`): Fecha normalizada a partir de `year` y `day_month`.
   - `Size in Kbyte` / `size_gb` (`float`): Capacidad del módulo en KB y convertida a GB (`Kbyte / 1,048,576`).
   - `Cost in USD` (`float`): Precio minorista en NewEgg.com en USD.
   - `usd_per_gb` (`float`): Costo unitario calculado (`Cost in USD / size_gb`).
   - `ddr_type` (`str`): Generación de memoria (`DDR3`, `DDR3L`, `DDR4`).
2. **CPUs Intel (`cpu_intel_clean_2018_2024.csv`):**
   - `processor_name` (`str`): Modelo de procesador Intel.
   - `launch_year` (`int`) / `launch_date` (`datetime`): Año y fecha de lanzamiento.
   - `launch_price_usd` (`int`): Precio oficial de lanzamiento (MSRP) en USD.
   - `passmark_cpu_mark` (`float`) y `passmark_per_dollar` (`float`): Rendimiento multi-hilo y eficiencia por dólar.
3. **Aceleradores y GPUs (`ai_hardware_clean_2018_2026.csv`):**
   - `Hardware name` (`str`), `Manufacturer` (`str`), `Type` (`str`: GPU/TPU/ASIC), `segmento` (`str`: `Data Center / IA` vs `Consumo / Workstation`).
   - `release_date` (`datetime`), `year` (`int`), `release_price_usd` (`float`), `memory_gb` (`float`).
4. **Hardware SBC por capacidad de RAM (`sbc_ram_prices_clean_2018_2026.csv`):**
   - `product` (`str`), `variant` (`str`), `date_dt` (`datetime`), `ram_gb` (`float`: 1, 2, 4, 8 o 16 GB), `usd` (`float`), `delta_usd` (`float`), `event` (`str`).

## Problemas detectados y reglas de limpieza aplicadas
- **Nulos en precios de GPU (`ml_hardware.csv`):** 123 de 183 filas no tenían `Release price (USD)` o fecha; se excluyeron antes del análisis (`183 → 60 → 33` entre 2018 y 2026).
- **Fechas mixtas en `prices.csv`:** 12 filas tenían formato `YYYY-MM` en lugar de `YYYY-MM-DD`; se estandarizaron a `YYYY-MM-01`. Además, 28 filas solo registraban variaciones (`delta_usd`) sin precio base `usd`.
- **Falsos positivos de almacenamiento eMMC como RAM:** Durante la verificación de `prices.csv`, la regex inicial capturó `8GB eMMC`, `16GB eMMC` y `32GB eMMC` en Compute Module 3+ como si fueran capacidad de RAM. Se corrigió el patrón a `(?:^|\()(\d+)\s*GB(?!\s*eMMC)`, reduciendo los registros limpios de 69 a **66** reales con RAM especificada.
- **Unidades heterogéneas en RAM:** Se convirtieron los valores de `Size in Kbyte` a gigabytes binarios (`1024 * 1024` KB = 1 GB) para obtener `usd_per_gb` comparable entre módulos de 8 GB, 16 GB, 32 GB y 64 GB.
