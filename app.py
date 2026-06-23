import streamlit as st
import pandas as pd
import joblib

# 1. Configuración estética de la página web
st.set_page_config(
    page_title="Sistema Antifraude Inteligente", 
    page_icon="🛡️", 
    layout="centered"
)

# Encabezados de la aplicación
st.title("🛡️ Core de Detección de Fraude en Tiempo Real")
st.write(
    "Esta interfaz simula el consumo del modelo de Regresión Logística por parte de un analista de riesgos "
    "o un sistema de pasarela de pagos automatizada."
)

# 2. Carga optimizada del modelo preentrenado
# Usamos el decorador @st.cache_resource para que Streamlit cargue el archivo .joblib
# solo UNA VEZ en memoria. Esto permite realizar inferencias en milisegundos.
@st.cache_resource
def cargar_modelo_antifraude():
    return joblib.load('modelo_regresion_logistica.joblib')

try:
    modelo = cargar_modelo_antifraude()
    st.sidebar.success("✅ Modelo matemático en línea y operativo.")
except Exception as e:
    st.sidebar.error("❌ Error al cargar el core del modelo.")
    st.error(f"Por favor, asegúrate de que 'modelo_regresion_logistica.joblib' esté en la misma ruta. Detalle: {e}")
    st.stop()

# 3. Formulario interactivo para capturar los datos entrantes de la transacción
st.header("Formulario de Evaluación de Transacción")

# El usuario introduce el monto mediante un control numérico
monto_solicitado = st.number_input(
    "Monto de la operación ($):", 
    min_value=1.0, 
    max_value=1000000.0, 
    value=1500.0, 
    step=100.0
)

# 4. Bloque de Inferencia al presionar el botón de ejecución
if st.button("Evaluar Riesgo de la Operación"):
    
    # IMPORTANTE: El modelo espera un DataFrame de Pandas con los mismos nombres de columnas que usó en Train
    datos_transaccion = pd.DataFrame([[monto_solicitado]], columns=['Monto'])
    
    # Solicitamos la probabilidad exacta de fraude (Inferencia)
    # .predict_proba devuelve [probabilidad_clase_0, probabilidad_clase_1]. Tomamos la posición [0][1].
    probabilidad_riesgo = modelo.predict_proba(datos_transaccion)[0][1]
    
    st.subheader("Dictamen del Sistema Inteligente")
    
    # Desplegamos una tarjeta visual con la métrica del score de riesgo
    st.metric(label="Score de Probabilidad de Fraude", value=f"{probabilidad_riesgo * 100:.2f}%")
    
    # Aplicamos la lógica del Umbral de Decisión (Fijado al 50%)
    if probabilidad_riesgo >= 0.70:
        st.error(
            "🚨 ALERTA DE SEGURIDAD: Operación BLOQUEADA automáticamente. "
            "El monto solicitado supera el comportamiento estadístico de transacciones legítimas."
        )
    else:
        st.success(
            "🟢 OPERACIÓN APROBADA: Transacción procesada con éxito. "
            "Los niveles de riesgo se encuentran dentro de las bandas permitidas."
        )