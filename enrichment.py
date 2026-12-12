import pandas as pd
import numpy as np

def enrich(clients, transactions):
    """Enriquece sin alterar segmentos. País principal por gasto; ticket por factura."""
    required=['Customer ID','Invoice','Country','TotalSpend']
    missing=set(required)-set(transactions.columns)
    if missing: raise ValueError('Faltan columnas: '+', '.join(sorted(missing)))
    t=transactions[required].copy()
    t['Customer ID']=pd.to_numeric(t['Customer ID'],errors='raise')
    t['TotalSpend']=pd.to_numeric(t['TotalSpend'],errors='raise')
    if t[['Customer ID','Invoice','TotalSpend']].isna().any().any() or not np.isfinite(t.TotalSpend).all() or (t.TotalSpend<=0).any():
        raise ValueError('Hay identificadores, facturas o importes inválidos.')
    t['Country']=t.Country.fillna('Desconocido').astype(str)
    totals=t.groupby('Customer ID').TotalSpend.sum()
    counts=t.groupby('Customer ID').Invoice.nunique()
    check=clients.set_index('Customer ID')
    if set(check.index)!=set(totals.index) or not np.allclose(check.Monetary,totals.reindex(check.index),rtol=1e-7,atol=.01) or not np.array_equal(check.Frequency,counts.reindex(check.index)):
        raise ValueError('El CSV no coincide con los clientes, gastos o frecuencias del entrenamiento. Usa la exportación original de la fase 1.')
    country=t.groupby(['Customer ID','Country'],as_index=False).TotalSpend.sum().sort_values(['Customer ID','TotalSpend','Country'],ascending=[True,False,True]).drop_duplicates('Customer ID')[['Customer ID','Country']]
    ticket=(totals/counts).rename('TicketPromedio').reset_index()
    return clients.merge(country,on='Customer ID',validate='one_to_one').merge(ticket,on='Customer ID',validate='one_to_one')
