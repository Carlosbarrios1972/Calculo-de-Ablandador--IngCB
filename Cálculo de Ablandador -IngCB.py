import streamlit as st
import math

# Configuración de modo App Móvil
st.set_page_config(
    page_title="Refil - Cálculos de Campo",
    page_icon="💧",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Estilo CSS para ocultar menús de Streamlit y que parezca App nativa
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stApp { bottom: 0px; }
    </style>
    """, unsafe_allow_html=True)

st.title("💧 Ablandamiento Iónico")
st.caption("Herramienta Técnica - Ingeniería en Filtración")

# --- TABLAS TÉCNICAS ---
tanques = {
    '9" x 48"': (9, 48), '10" x 35"': (10, 35), '10" x 54"': (10, 54),
    '12" x 52"': (12, 52), '13" x 54"': (13, 54), '14" x 65"': (14, 65),
    '16" x 65"': (16, 65), '18" x 65"': (18, 65), '21" x 62"': (21, 62),
    '24" x 72"': (24, 72), '30" x 72"': (30, 72), '36" x 72"': (36, 72)
}

factores_dureza = {
    "ppm (mg/l)": 1, "°f (Francés)": 10, "°dH (Alemán)": 17.8, 
    "gpg (USA)": 17.1, "meq/l": 50, "mmol/l": 100
}

# --- ENTRADA DE DATOS ---
with st.container():
    st.subheader("Configuración")
    col_a, col_b = st.columns(2)
    
    with col_a:
        modelo = st.selectbox("Tamaño del Tanque", list(tanques.keys()))
        pct_resina = st.slider("% Carga de Resina", 50, 70, 60)
    
    with col_b:
        dureza_in = st.number_input("Dureza de entrada", value=300.0)
        u_dureza = st.selectbox("Unidad", list(factores_dureza.keys()))

caudal_req = st.number_input("Caudal de Operación (m³/h)", value=1.0)

# --- CÁLCULOS LÓGICOS ---
d_pulg, h_pulg = tanques[modelo]
radio_m = (d_pulg * 0.0254) / 2
altura_m = h_pulg * 0.0254
area_m2 = math.pi * (radio_m**2)
vol_tanque_l = area_m2 * altura_m * 1000
vol_resina_l = vol_tanque_l * (pct_resina / 100)

dureza_ppm = dureza_in * factores_dureza[u_dureza]
capacidad_ciclo_m3 = (vol_resina_l * 50) / dureza_ppm if dureza_ppm > 0 else 0
velocidad_m_h = caudal_req / area_m2 if area_m2 > 0 else 0

# --- RESULTADOS TIPO "DASHBOARD" ---
st.divider()
st.subheader("Resultado del Cálculo")

res1, res2 = st.columns(2)
res1.metric("Resina Instalada", f"{vol_resina_l:.1f} Litros")
res2.metric("Ciclo de Trabajo", f"{capacidad_ciclo_m3:.2f} m³")

st.metric("Velocidad de paso", f"{velocidad_m_h:.2f} m/h")

# ALERTAS TÉCNICAS
if velocidad_m_h > 25:
    st.error("⚠️ VELOCIDAD ALTA: Posible fuga de dureza.")
elif velocidad_m_h < 5 and caudal_req > 0:
    st.warning("⚠️ VELOCIDAD BAJA: Riesgo de canalización.")
else:
    st.success("✅ Parámetros de flujo correctos.")

st.info(f"Capacidad del Tanque: {vol_tanque_l:.1f} L | Área: {area_m2:.3f} m²")