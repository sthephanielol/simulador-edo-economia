import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Configuración de la página web
st.set_page_config(page_title="Simulador EDO Económico", layout="centered")

st.title("📊 Simulador Dinámico de Consumo y Sostenibilidad Fiscal")
st.markdown("""
Este simulador resuelve una **Ecuación Diferencial Ordinaria (EDO) de 2do Orden** utilizando parámetros previamente calibrados mediante Inteligencia Artificial (Regresión Lineal).
""")

# --- BARRA LATERAL: CONTROLES INTERACTIVOS ---
st.sidebar.header("🕹️ Parámetros del Modelo")

# El usuario puede mover el nivel de apoyo fiscal en tiempo real
A_usuario = st.sidebar.slider(
    label="Nivel de Apoyo Fiscal (A)", 
    min_value=0.0, 
    max_value=15.0, 
    value=6.42, # Valor promedio original
    step=0.1
)

st.sidebar.subheader("Condiciones Iniciales (t=0)")
# CAMBIO CLAVE: Usamos sliders para cambiar las condiciones iniciales. ¡Esto hace que se mueva al arrastrar!
C0_usuario = st.sidebar.slider("Consumo Inicial (C0)", min_value=10.0, max_value=500.0, value=50.0, step=5.0)
v0_usuario = st.sidebar.slider("Velocidad Inicial (v0)", min_value=-50.0, max_value=150.0, value=2.0, step=2.0)

# --- PARÁMETROS FIJOS CALIBRADOS POR LA IA ---
intercepto = 7.2083
beta = 4.3576
gamma = 1.4645
alpha = -0.3478

# --- CÁLCULO DE LA EDO ---
def modelo(y, t, A_param):
    C, dCdt = y
    # Ecuación: d2C/dt2 = (gamma * dC/dt) + (alpha * C) + I + (beta * A)
    d2Cdt2 = (gamma * dCdt) + (alpha * C) + intercepto + (beta * A_param)
    return [dCdt, d2Cdt2]

# CAMBIO CLAVE: Bajamos el tiempo a 3 meses para el simulador interactivo.
# Esto evita que la escala explote al infinito y permite ver el movimiento de C0 y v0.
t = np.linspace(0, 1.5, 150)
y0 = [C0_usuario, v0_usuario]

# Resolver la EDO analíticamente usando odeint con el parámetro del slider
sol = odeint(modelo, y0, t, args=(A_usuario,))
consumo_proyectado = sol[:, 0]

# --- RENDERIZADO DE LA GRÁFICA ---
st.subheader("📈 Trayectoria Temporal del Consumo $C(t)$")

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(t, consumo_proyectado, label="Consumo Proyectado", color="#1E88E5", linewidth=2.5)
ax.axhline(0, color='black', linestyle='--', alpha=0.3)
ax.set_xlabel("Tiempo (Meses)")
ax.set_ylabel("Nivel de Consumo")

# CAMBIO CLAVE: Dejamos el eje Y libre pero controlado en el inicio para notar los saltos
ax.set_ylim(0, 500)

ax.grid(True, linestyle=':', alpha=0.6)
ax.legend()

# Mostrar la gráfica en la app web de Streamlit
st.pyplot(fig)

# --- ANÁLISIS ECONÓMICO EN TIEMPO REAL ---
st.subheader("🧐 Interpretación Económica")
st.write(f"Con un nivel de Apoyo Fiscal fijado en **{A_usuario}**, el sistema dinámico evalúa la fuerza de expansión.")

if A_usuario > 6.42:
    st.success("🚀 **Escenario Expansivo:** Al incrementar los apoyos por encima de la media histórica, el consumo acelera rápidamente debido al efecto multiplicador estructural ($\\beta = 4.3576$).")
else:
    st.warning("📉 **Escenario de Desaceleración:** La reducción de estímulos fiscales ralentiza la inercia del consumo, permitiendo evaluar el costo de oportunidad de la sostenibilidad fiscal.")

st.info("**Nota para el reporte:** La divergencia exponencial de la curva se debe a que una de las raíces características calculadas es positiva ($r_1 = 1.6724$), lo que denota un sistema inestable y dinámicamente expansivo.")