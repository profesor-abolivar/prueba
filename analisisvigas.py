import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

# Configuración de la página
st.set_page_config(page_title="Ingeniería Mecánica: Análisis de Vigas", layout="wide")

st.title("🏗️ Simulador Interactivo de Flexión de Vigas")
st.markdown("""
Esta aplicación calcula la deflexión de una viga simplemente apoyada. 
Como **docente**, puede usar este ejemplo para mostrar la relación entre parámetros físicos y resultados estructurales.
""")

# --- SIDEBAR: Parámetros de Entrada ---
st.sidebar.header("Configuración de la Viga")

# Widget: Slider para longitud
L = st.sidebar.slider("Longitud de la viga (m)", 1.0, 20.0, 10.0)

# Widget: Number Input para Carga
P = st.sidebar.number_input("Carga Puntual (N)", value=1000.0, step=100.0)

# Widget: Selectbox para Material (E)
materiales = {
    "Acero (ASTM A36)": 200e9,
    "Aluminio (6061)": 70e9,
    "Concreto": 25e9
}
material_sel = st.sidebar.selectbox("Material de la viga", list(materiales.keys()))
E = materiales[material_sel]

# Widget: Expander para Inercia
with st.sidebar.expander("Geometría de la Sección"):
    base = st.number_input("Base (m)", 0.1, 1.0, 0.2)
    altura = st.number_input("Altura (m)", 0.1, 1.0, 0.4)
    I = (base * altura**3) / 12  # Momento de Inercia Rectangular

# --- CÁLCULOS (Lógica de Ingeniería) ---
x = np.linspace(0, L, 100)
# Fórmula de deflexión (simplificada para carga central)
deflexion = (P * x / (48 * E * I)) * (3 * L**2 - 4 * x**2) * -1 # Multiplicamos por -1 para que baje

# --- VISUALIZACIÓN ---
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Gráfico de Deflexión")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=deflexion, mode='lines', name='Deflexión', line=dict(color='royalblue', width=4)))
    fig.update_layout(xaxis_title="Posición x (m)", yaxis_title="Deflexión (m)", template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Resultados Máximos")
    deflexion_max = np.min(deflexion)
    st.metric("Deflexión Máxima", f"{deflexion_max:.5f} m")
    st.metric("Inercia (I)", f"{I:.2e} m⁴")
    
    # Botón para descargar datos
    df_resultados = pd.DataFrame({'Posicion_m': x, 'Deflexion_m': deflexion})
    csv = df_resultados.to_csv(index=False)
    st.download_button("Descargar CSV de resultados", csv, "resultados_viga.csv", "text/csv")

st.info("💡 Consejo académico: Intente cambiar el material a Aluminio y observe cómo la deflexión aumenta debido al menor módulo de elasticidad.")