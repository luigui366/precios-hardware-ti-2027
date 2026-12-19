# Evolución de Precios de Hardware (2018–2026) — Planificación TI 2027

Proyecto final del curso **Fundamentos de Ciencia de Datos (ISIL 2026-20)**.

## Pregunta principal
¿Cómo han variado los precios de memorias RAM, CPUs, aceleradores de IA y hardware compacto por capacidad de memoria desde la etapa prepandemia hasta el boom reciente de la Inteligencia Artificial (2018–2026), y qué referencias aporta esta evolución a un **Gerente de TI** para planificar compras de equipos en **2027**?

## Fuentes de datos (Kaggle)
1. **Memorias RAM (1957–2024):** [excel007/memory-prices-1957-2024](https://www.kaggle.com/datasets/excel007/memory-prices-1957-2024) (CC0-1.0)
2. **CPUs Intel de consumo (1971–2024):** [basselashraf/intel-consumer-cpu-performance](https://www.kaggle.com/datasets/basselashraf/intel-consumer-cpu-performance) (CC BY 4.0)
3. **Aceleradores y GPUs de IA (2008–2026):** [haileycheng/ai-compute-data-centers-gpus-chips](https://www.kaggle.com/datasets/haileycheng/ai-compute-data-centers-gpus-chips) (CC BY 4.0)
4. **Hardware SBC por capacidad de RAM (2012–2026):** [philippschweizer/raspberry-pi-prices-and-lifecycle](https://www.kaggle.com/datasets/philippschweizer/raspberry-pi-prices-and-lifecycle) (CC BY 4.0)

## Estructura del repositorio
```text
data/raw/        CSVs originales descargados desde Kaggle (sin modificar)
data/clean/      CSVs limpios generados por analysis/02_limpiar_datos.py
analysis/        Scripts en Python (descarga, limpieza, estadisticas y graficos)
outputs/         Tablas CSV/JSON y 4 visualizaciones PNG generadas por codigo
docs/            Pagina web estatica (index.html + assets/) lista para GitHub Pages
```

## Cómo ejecutar el análisis
```bash
pip install -r requirements.txt
python analysis/01_descargar_datos.py
python analysis/02_limpiar_datos.py
python analysis/03_analizar_y_graficar.py
```

## Enlace a la página publicada
*Pendiente: actualizar aquí con tu URL de GitHub Pages / Vercel / Netlify una vez desplegado `/docs`.*
