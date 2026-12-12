from pathlib import Path
import json
import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st
from enrichment import enrich

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
st.set_page_config(page_title='Customer Analytics | Grupo 4', page_icon='📊', layout='wide')
@st.cache_data
def load():
    return (pd.read_csv(DATA/'clientes_segmentados.csv'), pd.read_csv(DATA/'comparacion_modelos.csv'), pd.read_csv(DATA/'evaluacion_kmeans.csv'), pd.read_csv(DATA/'evaluacion_dbscan.csv'), json.loads((DATA/'metadata.json').read_text()))
df, comparison, km, db, meta = load()
st.title('Customer Analytics')
st.caption('GRUPO 4  /  ONLINE RETAIL II  /  SEGMENTACIÓN RFM')
st.sidebar.header('Filtros de clientes')
upload = st.sidebar.file_uploader('Transacciones limpias (opcional)', type='csv', help='Archivo datos_transacciones_limpios.csv de la fase 1. No se guarda en el servidor de forma permanente por esta aplicación.')
extra = upload if upload is not None else DATA/'datos_transacciones_limpios.csv'
ready = False
complement = DATA/'clientes_complemento.csv'
if complement.exists():
    df = df.merge(pd.read_csv(complement), on='Customer ID', validate='one_to_one')
    ready = True
    st.sidebar.success('País principal y ticket promedio disponibles.')
if upload is not None or extra.exists():
    try:
        df = enrich(df.drop(columns=['Country','TicketPromedio'], errors='ignore'), pd.read_csv(extra))
        ready = True
        st.sidebar.success('País principal y ticket promedio disponibles.')
    except (ValueError, KeyError, TypeError, pd.errors.ParserError) as e:
        st.sidebar.error(f'No se incorporaron las transacciones: {e}')
if not ready:
    st.info('Modo RFM: falta el CSV de transacciones limpias. País y ticket promedio real se habilitarán al cargarlo; los demás filtros funcionan.')
segments = sorted(df.Segmento.unique())
selected = st.sidebar.multiselect('Segmento', segments, default=segments)
def range_filter(col, label):
    lo, hi = float(df[col].min()), float(df[col].max())
    if lo == hi: return (lo, hi)
    return st.sidebar.slider(label, lo, hi, (lo, hi))
r = range_filter('Recency','Recencia (días)')
f = range_filter('Frequency','Frecuencia (facturas)')
view = df[df.Segmento.isin(selected) & df.Recency.between(*r) & df.Frequency.between(*f)].copy()
if ready:
    countries = sorted(df.Country.unique())
    chosen = st.sidebar.multiselect('País principal', countries, default=countries)
    t = range_filter('TicketPromedio','Ticket promedio (£)')
    view = view[view.Country.isin(chosen) & view.TicketPromedio.between(*t)]
st.sidebar.caption('Los filtros afectan los gráficos de clientes; las métricas de modelos corresponden al entrenamiento global.')
colors = {'Alto valor activo':'#087f8c','Menor actividad reciente':'#5664c8'}
def chart(fig):
    fig.update_layout(margin=dict(l=15,r=15,t=45,b=15), legend_title_text='Segmento')
    st.plotly_chart(fig, use_container_width=True)
def money(x): return f'£{x:,.2f}'
if view.empty: st.warning('No hay clientes con estos filtros. Modifica la selección en la barra lateral.')
a,b,c,d = st.columns(4)
a.metric('Clientes seleccionados',f'{len(view):,}')
b.metric('Segmentos visibles',view.Segmento.nunique())
c.metric('Ventas históricas',money(view.Monetary.sum()))
d.metric('Modelo global',meta['modelo'])
tab1,tab2,tab3,tab4 = st.tabs(['Resumen comercial','Análisis RFM y PCA','Evaluación de modelos','Clientes y estrategias'])
with tab1:
    st.subheader('Distribución y valor comercial')
    if not view.empty:
        p = view.groupby('Segmento',as_index=False).agg(Clientes=('Customer ID','size'),Ventas=('Monetary','sum'),Recencia=('Recency','median'),Frecuencia=('Frequency','median'),Gasto=('Monetary','median'))
        a,b=st.columns(2)
        with a: chart(px.pie(p,names='Segmento',values='Clientes',hole=.55,color='Segmento',color_discrete_map=colors,title='Participación por clientes'))
        with b: chart(px.bar(p,x='Segmento',y='Ventas',color='Segmento',color_discrete_map=colors,title='Valor monetario por segmento (£)'))
        st.dataframe(p.round(2),hide_index=True,use_container_width=True)
        if ready:
            chart(px.bar(view.groupby('Country',as_index=False).Monetary.sum().nlargest(15,'Monetary'),x='Monetary',y='Country',orientation='h',title='Gasto de clientes agrupado por país principal (top 15)'))
    st.caption('Monetary representa el gasto acumulado del cliente en compras positivas del periodo histórico; no es utilidad ni pronóstico.')
with tab2:
    st.subheader('Comportamiento de los clientes')
    if not view.empty:
        chart(px.scatter(view,x='PC1',y='PC2',color='Segmento',color_discrete_map=colors,hover_data=['Customer ID','Recency','Frequency','Monetary'],title='Proyección PCA de los segmentos',opacity=.65))
        st.caption('PCA se usa para visualizar; los modelos se entrenaron en las tres variables RFM escaladas.')
        for col,label in [('Recency','Recencia (días)'),('Frequency','Frecuencia (facturas)'),('Monetary','Valor monetario (£)')]:
            temp=view.assign(Valor=np.log1p(view[col])) if col!='Recency' else view.assign(Valor=view[col])
            chart(px.box(temp,x='Segmento',y='Valor',color='Segmento',color_discrete_map=colors,points=False,title=label + (' — escala log1p' if col!='Recency' else '')))
with tab3:
    st.subheader('Comparación global de algoritmos')
    st.dataframe(comparison.round(4),hide_index=True,use_container_width=True)
    a,b=st.columns(2)
    with a: chart(px.bar(comparison,x='modelo',y='silhouette',color='modelo',title='Silhouette (mayor es mejor)'))
    with b: chart(px.bar(comparison,x='modelo',y='davies_bouldin',color='modelo',title='Davies-Bouldin (menor es mejor)'))
    st.caption('DBSCAN se evalúa sobre los puntos no considerados ruido; K-Means sobre todos. Las métricas de esta tabla no tienen exactamente la misma población. El notebook incluye la comparación sobre clientes comunes.')
    st.success('Modelo seleccionado en el notebook: '+meta['modelo']+'. Cobertura completa y mejores métricas en las configuraciones evaluadas.')
    chart(px.line(km,x='k',y='inercia',markers=True,title='Método del codo'))
    chart(px.line(km,x='k',y='silhouette',markers=True,title='Silhouette según cantidad de grupos'))
    with st.expander('Configuraciones evaluadas de DBSCAN'): st.dataframe(db.round(4),hide_index=True,use_container_width=True)
with tab4:
    st.subheader('Acciones comerciales sugeridas')
    for seg in selected:
        subset=view[view.Segmento==seg]
        if not subset.empty:
            st.markdown(f'**{seg} · {len(subset):,} clientes**')
            st.write(subset.Estrategia.iloc[0])
    cols=['Customer ID','Segmento','Recency','Frequency','Monetary','Estrategia']+(['Country','TicketPromedio'] if ready else [])
    st.dataframe(view[cols],hide_index=True,use_container_width=True)
    st.download_button('Descargar clientes filtrados (CSV)',view[cols].to_csv(index=False).encode('utf-8-sig'),'clientes_filtrados.csv','text/csv')
st.divider()
st.caption('Proyecto académico · Datos históricos 2009–2011 · Grupo 4 · Las estrategias son propuestas, no resultados de campañas reales.')
