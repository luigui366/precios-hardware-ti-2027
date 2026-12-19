# Especificación del Proyecto

## 1. Pregunta principal
¿Cómo han variado los precios de memorias RAM, CPUs, aceleradores de IA y equipos compactos por capacidad de memoria desde la etapa prepandemia hasta el boom reciente de la Inteligencia Artificial (2018–2026), y qué implicaciones tiene esto para planificar la compra de equipos de TI en 2027?

## 2. Usuario y decisión que apoya
- **Usuario:** Gerente encargado de TI.
- **Decisión que apoya:** Definir presupuesto, prioridades y momento de compra de equipos para el 2027 (distinguir qué componentes muestran estabilidad o mejora costo/beneficio frente a los que sufren inflación acelerada por demanda de IA y memoria).

## 3. Alcance confirmado
- **Fuente:** 4 datasets públicos en CSV de Kaggle (ver `datos.md`).
- **Periodos de análisis:**
  - `1. Prepandemia (2018-2019)`
  - `2. Pandemia (2020-2022)`
  - `3. Boom IA (2023-2026)`
- **Lenguaje y librerías:** Python (`pandas`, `matplotlib`, `seaborn`).
- **Qué queda para después:** Modelos predictivos formales para 2027 y scraping de precios locales en soles en tiendas de Perú.

## 4. Preguntas de análisis y visualizaciones generadas
1. **Memorias RAM (`fig1_ram_usd_por_gb_2018_2024.png`):** ¿Cómo evolucionó el costo unitario (USD/GB) de la RAM minorista entre 2018 y 2024?
2. **CPUs Intel (`fig2_cpu_precio_vs_rendimiento_2018_2024.png`):** ¿Cuánto aumentó el precio de lanzamiento frente al rendimiento por dólar (`PassMark / USD`) entre 2018 y 2024?
3. **Aceleradores y GPUs (`fig3_aceleradores_ia_precios_2018_2026.png`):** ¿Cuánto escalaron los precios de lanzamiento de GPUs y chips de IA entre prepandemia y el boom de IA (2018–2026)?
4. **Choque de memoria 2025–2026 (`fig4_impacto_ram_2025_2026_sbc.png`):** ¿Cómo impactaron las alzas de 2025–2026 según la capacidad de RAM integrada (1 GB vs 4 GB / 8 GB / 16 GB)?

## 5. Criterios de aceptación
- [x] Datos reales descargados de Kaggle en `data/raw/` sin edición manual.
- [x] Conteo exacto de registros antes y después documentado (`outputs/resumen_limpieza.csv`).
- [x] Cero duplicados, tipos y unidades corregidos (`data/clean/*.csv`).
- [x] Estadísticas descriptivas y comparación por etapas generadas por Python (`outputs/*.csv`, `outputs/resumen_estadisticas.json`).
- [x] 4 visualizaciones generadas por Python en `outputs/` con título, ejes, unidades y fuente.
- [x] Página estática en `docs/index.html` conectada a `docs/assets/` y citando las 4 fuentes de Kaggle.
- [x] Repositorio público en GitHub y despliegue verificado (GitHub Pages: https://luigui366.github.io/precios-hardware-ti-2027/).
