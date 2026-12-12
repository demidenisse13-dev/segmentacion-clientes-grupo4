# Segmentación de clientes E-Commerce — Grupo 4

Proyecto académico de aprendizaje no supervisado con Online Retail II (2009–2011).

## Objetivo
Identificar perfiles comerciales de clientes mediante recencia, frecuencia y valor monetario (RFM), para proponer acciones de fidelización y reactivación.

## Metodología
1. Limpieza: excluir registros sin cliente y compras con cantidad o precio no positivos.
2. RFM: recencia respecto al día posterior a la última transacción, número de facturas únicas y suma de gasto. Transformación log1p y StandardScaler.
3. Clustering: K-Means y DBSCAN; evaluación con Silhouette, Davies-Bouldin y cobertura. PCA para visualización.
4. Dashboard: exploración interactiva de segmentos y estrategias propuestas.

## Resultados
5.878 clientes. K-Means con k=2, cobertura 100%, Silhouette 0.4351 y Davies-Bouldin 0.8726. DBSCAN: cobertura 93.82%, Silhouette 0.3041 y Davies-Bouldin 0.9882 (excluyendo ruido). La comparación directa sobre clientes comunes se documenta en el notebook. Segmentos: alto valor activo (2.322), menor actividad reciente (3.556). No constituyen predicciones de comportamiento futuro.

## Ejecutar en Windows
Instalar Python 3.11 o 3.12 y ejecutar `INICIAR_WINDOWS.bat` o abrir una terminal en esta carpeta:

```bash
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

## Publicación
Subir el contenido de esta carpeta a un repositorio GitHub. En https://share.streamlit.io/ conectar GitHub, elegir repositorio, rama main y ruta `app.py`. El propietario necesita permisos de administración. No subir `.venv` ni datos privados.

## Estructura
- `notebooks/`: tres fases del análisis, conservadas sin modificaciones.
- `data/`: resultados del clustering, perfiles y evaluaciones.
- `models/`: modelos serializados de la fase 3 (scikit-learn 1.6.1).
- `app.py`: dashboard; no reentrena ni carga objetos joblib.
- `enrichment.py`: incorporación de país principal (mayor gasto) y ticket promedio (gasto total / facturas únicas). Valida coincidencia con RFM.

## Pendientes y limitaciones
Los filtros de país y ticket promedio están habilitados desde el inicio mediante `data/clientes_complemento.csv`, generado a partir de 805.549 transacciones limpias y validado contra los 5.878 clientes del clustering. Se identificaron 41 países principales. El CSV original de 74 MB no se incluye para facilitar la publicación; puede cargarse opcionalmente desde la barra lateral. El país principal es el de mayor gasto por cliente; el ticket es gasto total dividido por facturas únicas. Para predecir segmentos de nuevos clientes con el modelo serializado, conservar el escalador original y aplicar log1p antes de escalar. Los notebooks originales pueden necesitar ajustes de rutas y documentación. Falta incorporar diapositivas y enlace al video de sustentación al repositorio final.

Fuente: https://archive.ics.uci.edu/dataset/502/online+retail+ii
