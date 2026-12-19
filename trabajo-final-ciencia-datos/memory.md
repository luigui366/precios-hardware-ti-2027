# Memoria del Proyecto

## Estado actual
- **Etapa actual:** Limpieza, análisis, 4 visualizaciones y página estática `docs/index.html` completadas y verificadas.
- **Pendiente del usuario:** Subir el repositorio a GitHub, activar GitHub Pages (carpeta `docs/`) o desplegar en Vercel/Netlify, redactar el informe PDF (5–6 páginas) y grabar el video de 2–3 minutos antes del 19/12 a las 11:59 a.m.

## Decisiones confirmadas
- **Usuario objetivo:** Gerente encargado de TI (compras de equipos 2027).
- **Enfoque de datos:** Opción C con 4 datasets públicos de Kaggle en CSV.
- **Stack técnico:** Python (`pandas`, `matplotlib`, `seaborn`, `kaggle`).

## Comprobaciones ejecutadas
| Etapa | Comprobación | Resultado esperado | Estado |
| --- | --- | --- | --- |
| Entorno | Skill `inicia-tu-proyecto-datos` y librerías | Skill y paquetes instalados | Completado |
| Obtención | Ejecutar `analysis/01_descargar_datos.py` | 4 CSV originales en `data/raw/` | Completado (416, 30, 183, 136 filas) |
| Limpieza | Ejecutar `analysis/02_limpiar_datos.py` | 4 CSV limpios en `data/clean/` + conteo antes/después | Completado (66, 10, 33, 66 filas 2018+) |
| Análisis | Ejecutar `analysis/03_analizar_y_graficar.py` | Tablas CSV/JSON y 4 gráficos PNG en `outputs/` | Completado e inspeccionado visualmente |
| Web | Verificar `docs/index.html` y `docs/assets/` | Página estática usando solo outputs generados | Completado |
| Publicación | Subir a GitHub y validar URL pública | Repo y web accesibles sin login | Pendiente (acción del usuario) |

## Próximo paso concreto
1. Crear un repositorio público en GitHub y subir esta carpeta (`git init`, `git add .`, `git commit`, `git push`).
2. Activar **GitHub Pages** apuntando a la rama `main` y carpeta `/docs` (o desplegar `/docs` en Vercel/Netlify) y comprobar el enlace en ventana incógnito.
3. Redactar el informe PDF (5–6 páginas + portada) y grabar el video (2–3 min) mostrando el rostro.

## Registro de IA (para el apartado 4 del informe)
| Qué se pidió al agente | Qué aportó el agente | Qué se aceptó o modificó | Cómo se comprobó |
| --- | --- | --- | --- |
| Instalar entorno y buscar datasets en Kaggle | Instaló `kaggle` CLI y localizó 4 datasets reales de Kaggle cubriendo RAM, CPUs Intel, GPUs/IA y hardware SBC 2018–2026 | Se aceptó combinar los 4 datasets para cubrir todo el arco prepandemia–boom IA sin inventar cifras | Se ejecutó `01_descargar_datos.py` y se inspeccionaron columnas y licencias en `data/raw/` |
| Limpiar datos y extraer capacidad de RAM | Propuso reglas de limpieza y regex para extraer GB de RAM en `prices.csv` | Se detectó y modificó la regex porque capturaba almacenamiento `eMMC` (`8GB eMMC`, `16GB eMMC`) como RAM en 3 filas de 2019 | Se imprimieron las filas `<= 2022` de `sbc_ram_prices_clean_2018_2026.csv` y se verificó que los registros válidos bajaron de 69 a 66 |
| Generar 4 visualizaciones y página web | Creó `03_analizar_y_graficar.py` y `docs/index.html` | Se ajustaron posiciones de etiquetas en `fig2` y `fig3` y precisión decimal (`$67.50`) en `fig4` | Se abrieron las 4 imágenes PNG para validar que no existieran etiquetas superpuestas ni cortadas |
