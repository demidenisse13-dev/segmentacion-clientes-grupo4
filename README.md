
# Segmentación de Clientes E-Commerce

## Grupo 4 | Ciencia de Datos y Machine Learning

Proyecto académico orientado a la segmentación de clientes de comercio electrónico mediante técnicas de aprendizaje no supervisado, utilizando métricas RFM y algoritmos de clustering para apoyar la toma de decisiones comerciales.

## Dashboard interactivo

La aplicación se encuentra publicada en Streamlit Community Cloud y permite explorar los resultados del proyecto sin instalar programas adicionales.

[Acceder al dashboard Customer Analytics](https://segmentacion-clientes-grupo4.streamlit.app/)

## 1. Problemática

Las empresas de comercio electrónico generan grandes cantidades de información sobre las transacciones de sus clientes. Sin embargo, identificar patrones de consumo y perfiles comerciales puede resultar complejo cuando no se utilizan herramientas de análisis de datos.

Este proyecto busca identificar grupos de clientes con comportamientos similares para facilitar la formulación de estrategias de fidelización, reactivación y marketing personalizado.

## 2. Objetivos

### Objetivo general

Desarrollar un sistema de segmentación de clientes mediante métricas RFM y algoritmos de clustering que permita identificar perfiles de consumo y apoyar la toma de decisiones comerciales.

### Objetivos específicos

- Procesar y explorar el historial de transacciones.
- Construir las variables RFM por cliente.
- Implementar y comparar K-Means y DBSCAN.
- Evaluar y seleccionar el modelo de segmentación.
- Desarrollar un dashboard interactivo.
- Proponer estrategias comerciales para los segmentos identificados.

## 3. Dataset

Se utilizó el conjunto de datos Online Retail II, disponible en UCI Machine Learning Repository, correspondiente a transacciones históricas de un comercio electrónico británico entre 2009 y 2011.

| Indicador | Valor |
|---|---:|
| Periodo de estudio | 2009-2011 |
| Transacciones limpias | 805.549 |
| Clientes analizados | 5.878 |
| Países principales identificados | 41 |
| Moneda | Libras esterlinas (GBP) |

Fuente: [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

## 4. Tecnologías utilizadas

- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Plotly
- Streamlit
- GitHub
- Streamlit Community Cloud

## 5. Metodología

### Fase 1: Limpieza y análisis exploratorio (EDA)

- Carga del conjunto de datos original.
- Eliminación de registros sin identificador de cliente.
- Filtrado de cantidades y precios no positivos.
- Conversión de fechas.
- Cálculo del valor monetario de las transacciones.
- Exploración estadística de los datos.

### Fase 2: Ingeniería de variables RFM

Se construyeron tres características por cliente:

| Variable | Descripción |
|---|---|
| Recency | Días transcurridos desde la última compra. |
| Frequency | Número de facturas únicas. |
| Monetary | Valor total de las compras. |

Se aplicó una transformación logarítmica log1p y posteriormente StandardScaler para estandarizar las variables utilizadas durante el entrenamiento.

### Fase 3: Machine Learning

Se implementaron dos algoritmos de aprendizaje no supervisado:

- K-Means: agrupación de clientes mediante centroides.
- DBSCAN: agrupación basada en densidad y detección de ruido.

Se exploraron diferentes configuraciones de los algoritmos y se utilizaron las siguientes herramientas de evaluación:

- Método del codo.
- Silhouette Score.
- Índice Davies-Bouldin.
- Cobertura de clientes.

También se utilizó PCA para representar los segmentos en dos dimensiones y facilitar su visualización.

### Fase 4: Dashboard interactivo

Se desarrolló una aplicación mediante Streamlit y Plotly para visualizar los resultados y facilitar el análisis comercial.

El dashboard incluye:

- Indicadores generales de clientes y ventas históricas.
- Distribución de segmentos.
- Análisis RFM.
- Visualización PCA.
- Comparación de algoritmos.
- Estrategias de marketing.
- Tabla interactiva de clientes.
- Exportación de resultados filtrados.

Los filtros disponibles permiten analizar los clientes por segmento, país principal, recencia, frecuencia y ticket promedio.

## 6. Evaluación de modelos

| Métrica | K-Means | DBSCAN |
|---|---:|---:|
| Grupos identificados | 2 | 2 |
| Silhouette Score | 0.4351 | 0.3041 |
| Davies-Bouldin | 0.8726 | 0.9882 |
| Cobertura | 100% | 93.82% |

Se seleccionó K-Means con dos grupos debido a sus mejores métricas internas y su capacidad para asignar un segmento a todos los clientes.

Las métricas de DBSCAN excluyen los registros considerados ruido. Para una comparación adicional sobre los mismos clientes, K-Means obtuvo un Silhouette Score de 0.4405 frente a 0.3041 de DBSCAN.

## 7. Resultados de la segmentación

| Indicador | Alto valor activo | Menor actividad reciente |
|---|---:|---:|
| Clientes | 2.322 | 3.556 |
| Participación | 39.50% | 60.50% |
| Recencia mediana | 23 días | 290 días |
| Frecuencia mediana | 8 facturas | 2 facturas |
| Gasto mediano | £2.905,10 | £422,59 |
| Ventas históricas | £15.506.971,29 | £2.236.457,89 |

### Principales hallazgos

- Se analizaron 5.878 clientes.
- Se identificaron dos segmentos comerciales.
- Las ventas históricas analizadas ascienden a £17.743.429,18.
- El 39.50% de los clientes concentra aproximadamente el 87.4% de las ventas históricas.
- Los clientes de alto valor presentan mayor frecuencia de compra, mayor gasto y menor recencia mediana.

## 8. Estrategias de marketing

### Alto valor activo

- Programas de fidelización.
- Beneficios exclusivos.
- Recompensas por compras frecuentes.
- Promociones personalizadas.

### Menor actividad reciente

- Campañas de reactivación.
- Descuentos para incentivar nuevas compras.
- Recomendaciones personalizadas.
- Comunicación de nuevos productos y promociones.

Estas estrategias son propuestas basadas en los patrones históricos identificados.

## 9. Estructura del repositorio

    segmentacion-clientes-grupo4/
    |
    |-- data/
    |   |-- clientes_complemento.csv
    |   |-- clientes_segmentados.csv
    |   |-- comparacion_modelos.csv
    |   |-- evaluacion_dbscan.csv
    |   |-- evaluacion_kmeans.csv
    |   |-- perfil_segmentos.csv
    |   |-- metadata.json
    |
    |-- models/
    |   |-- modelo.joblib
    |   |-- pca.joblib
    |
    |-- notebooks/
    |   |-- 01_Limpieza_y_EDA.ipynb
    |   |-- 02_Variables_RFM.ipynb
    |   |-- 03_Machine_Learning_Clustering_Ejecutado.ipynb
    |
    |-- app.py
    |-- enrichment.py
    |-- requirements.txt
    |-- INICIAR_WINDOWS.bat
    |-- .gitignore
    |-- README.md

## 10. Ejecución local

### Requisitos

- Python 3.11 o 3.12 recomendado.
- Conexión a Internet para instalar las dependencias.

### Clonar el repositorio

```bash
git clone https://github.com/demidenisse13-dev/segmentacion-clientes-grupo4.git
cd segmentacion-clientes-grupo4
```

También es posible descargar el proyecto desde GitHub mediante Code > Download ZIP.

### Ejecutar en Windows

Abrir el archivo INICIAR_WINDOWS.bat.

Como alternativa, ejecutar los siguientes comandos desde la carpeta del proyecto:

```bash
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

El dashboard estará disponible en:

http://localhost:8501

## 11. Consideraciones y limitaciones

- Los resultados corresponden a datos históricos del periodo 2009-2011.
- Los segmentos representan patrones de comportamiento observados, no predicciones de compras futuras.
- El país principal de cada cliente corresponde al país donde registró el mayor gasto.
- El ticket promedio se calcula dividiendo el gasto total entre el número de facturas únicas.
- El dashboard utiliza resultados previamente entrenados y no requiere volver a entrenar los modelos.
- El modelo serializado fue generado con Scikit-learn 1.6.1.
- Para clasificar nuevos clientes se requiere reproducir la transformación logarítmica y utilizar el escalador original del entrenamiento.
- El archivo completo de transacciones limpias no se incluye debido a su tamaño. Los datos complementarios necesarios para los filtros ya se encuentran incorporados.
- Para reproducir el procesamiento completo se debe descargar el dataset original y ejecutar los notebooks en orden.

## 12. Conclusiones

La aplicación de métricas RFM y técnicas de clustering permitió identificar dos perfiles de clientes con diferencias importantes en frecuencia de compra, recencia y valor monetario.

K-Means presentó mejores resultados que DBSCAN bajo las configuraciones evaluadas.

El dashboard interactivo facilita la interpretación de los segmentos y permite explorar información relevante para la formulación de estrategias comerciales.

Como trabajo futuro se propone incorporar transacciones recientes, evaluar otros algoritmos de segmentación y actualizar periódicamente los perfiles de clientes.

## 13. Video demostrativo

En el siguiente video se presenta la metodología del proyecto, los resultados de Machine Learning, el funcionamiento del dashboard interactivo y los principales hallazgos comerciales.

[Ver video demostrativo del Grupo 4 en YouTube](https://youtu.be/fPoIc7Aiumo)

## 14. Presentación

[Consultar diapositivas de sustentación del Grupo 4](./Presentaci%C3%B3n%20Grupo%204.pdf)

---

Proyecto académico desarrollado por el Grupo 4.

Ciencia de Datos y Machine Learning — ESPOL, 2026.

