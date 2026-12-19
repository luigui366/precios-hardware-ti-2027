# Reglas del Proyecto (AGENTS.md)

- **Lenguaje y librerías:** Python (`pandas`, `matplotlib`, `seaborn`).
- **Estructura del repositorio:**
  - `data/raw/` — CSV originales descargados de Kaggle (no editar a mano).
  - `data/clean/` — CSV limpios generados por scripts en `analysis/`.
  - `analysis/` — Scripts `.py` para descarga, limpieza, análisis descriptivo y generación de gráficos.
  - `outputs/` — Tablas resumen (CSV/JSON) y gráficos (PNG) generados por el código.
  - `docs/` — Página web estática (`index.html`) para publicar en GitHub Pages / Vercel / Netlify.
- **Reglas obligatorias:**
  1. Leer `especificacion.md`, `datos.md` y `memory.md` antes de implementar cambios.
  2. No inventar datos, cifras, nombres de columnas ni resultados; marcar como pendiente lo no ejecutado.
  3. Todo cálculo, estadística y gráfico debe generarse mediante código Python.
  4. La página web en `docs/` solo debe mostrar resultados e imágenes generadas en `outputs/`, citando la fuente de los datos.
  5. No modificar los archivos dentro de `data/raw/`.
  6. Proponer o actualizar el plan antes de cambiar el alcance.
  7. Verificar cada etapa y registrar el resultado real en `memory.md`.
