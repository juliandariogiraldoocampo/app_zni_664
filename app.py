import streamlit as st
import pandas as pd

## CARGA DE DATOS ================================

ruta = 'data/ZNI.csv'
df = pd.read_csv(ruta)


## ANALISIS DE DATOS ==============================
filas = df.shape[0]
columnas = df.shape[1]


## VISUALIZACIÓN DE DATOS ==========================

### Indicadores en dos columnas
col1, col2 = st.columns(2)
with col1:
    with st.container(border=True):
        st.text("Número de filas")
        st.subheader(filas)
with col2:
    with st.container(border=True):
        st.text("Número de Columnas")
        st.subheader(columnas)

### Otra forma de mostrar los indicadores
col3, col4 = st.columns(2)
with col3:
    st.metric('Número de filas', filas, border=True)
with col4:
    st.metric('Número de columnas', columnas, border=True)   
