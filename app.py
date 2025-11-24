import streamlit as st
import plotly.express as px
import pandas as pd

# ---------------------------
# ConfiguraciÃ³n de la pÃ¡gina
# ---------------------------
st.set_page_config(
    page_title="NivelaciÃ³n Municipal IA",
    page_icon="ğŸ§®",
    layout="wide"
)

# ---------------------------
# Estado de la aplicaciÃ³n
# ---------------------------
if "fase" not in st.session_state:
    st.session_state.fase = "principal"  # "principal" o "remedial"
if "respuesta_principal" not in st.session_state:
    st.session_state.respuesta_principal = None
if "respuesta_remedial" not in st.session_state:
    st.session_state.respuesta_remedial = None

# ---------------------------
# Sidebar: Panel Docente
# ---------------------------
st.sidebar.title("ğŸ“Š Panel Docente")

# Datos simulados para el grÃ¡fico
data = pd.DataFrame({
    "Estado": ["Alumnos en Riesgo de DeserciÃ³n", "Alumnos Seguros"],
    "Cantidad": [12, 38]  # Ejemplo de datos de un curso o establecimiento
})

fig = px.bar(
    data,
    x="Estado",
    y="Cantidad",
    title="DistribuciÃ³n de Alumnos segÃºn Riesgo",
    text="Cantidad"
)

fig.update_layout(
    xaxis_title="Estado",
    yaxis_title="NÃºmero de alumnos",
    title_x=0.1
)

st.sidebar.plotly_chart(fig, use_container_width=True)
st.sidebar.caption(
    "Datos simulados para monitoreo municipal.\n"
    "Permite al docente visualizar rÃ¡pidamente el riesgo de deserciÃ³n."
)

# ---------------------------
# Contenido principal
# ---------------------------
st.title("ğŸ« NivelaciÃ³n Municipal IA")
st.write(
    "Simulador de intervenciÃ³n adaptativa con IA para reforzar brechas en ecuaciones."
)

# Pregunta principal (ecuaciÃ³n cuadrÃ¡tica)
pregunta_principal = "Resuelve la ecuaciÃ³n cuadrÃ¡tica:  \n**3xÂ² - 5x - 12 = 0**"
opciones_principal = [
    "x = 3 y x = -4/3",
    "x = 4 y x = -3/2",
    "x = 2 y x = -6",
    "La ecuaciÃ³n no tiene soluciÃ³n real"
]
respuesta_correcta_principal = "x = 3 y x = -4/3"

# Pregunta remedial (mÃ¡s sencilla: ecuaciÃ³n lineal)
pregunta_remedial = "Resuelve la ecuaciÃ³n lineal:  \n**3x - 5 = 10**"
opciones_remedial = ["x = 2", "x = 3", "x = 5", "x = 10"]
respuesta_correcta_remedial = "x = 5"

# ---------------------------
# LÃ³gica de la fase principal
# ---------------------------
if st.session_state.fase == "principal":
    st.subheader("ğŸ”¹ Pregunta de EcuaciÃ³n CuadrÃ¡tica (Nivel Desafiante)")
    st.write(pregunta_principal)

    seleccion_principal = st.radio(
        "Selecciona una alternativa:",
        opciones_principal,
        key="q_principal"
    )

    if st.button("Responder", key="btn_principal"):
        st.session_state.respuesta_principal = seleccion_principal

        if seleccion_principal == respuesta_correcta_principal:
            # Respuesta correcta: mostrar medalla (gamificaciÃ³n)
            st.success("âœ… Â¡Correcto! Has resuelto bien la ecuaciÃ³n cuadrÃ¡tica.")
            st.markdown(
                """
                <div style="font-size:50px; text-align:center;">
                    ğŸ…
                </div>
                <div style="text-align:center; font-weight:bold;">
                    Â¡Has ganado una medalla por tu logro!
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            # Respuesta incorrecta: feedback + cambio de fase a remedial
            st.error("âŒ La respuesta no es correcta.")
            st.info("ğŸ¤– IA detectando brecha de aprendizaje...")
            st.write(
                "Parece que hubo una dificultad al trabajar con la ecuaciÃ³n cuadrÃ¡tica. "
                "Para dominar este tipo de problemas, primero necesitamos estar muy seguros "
                "con las ecuaciones de primer grado. Practiquemos una mÃ¡s sencilla para reforzar esa base."
            )
            st.session_state.fase = "remedial"

# ---------------------------
# LÃ³gica de la fase remedial
# ---------------------------
if st.session_state.fase == "remedial":
    st.subheader("ğŸ” Pregunta de NivelaciÃ³n (EcuaciÃ³n Lineal)")
    st.write(
        "Esta pregunta es mÃ¡s sencilla y te ayudarÃ¡ a reforzar la base necesaria para "
        "volver a enfrentar ecuaciones cuadrÃ¡ticas con mÃ¡s seguridad."
    )
    st.write(pregunta_remedial)

    seleccion_remedial = st.radio(
        "Selecciona una alternativa:",
        opciones_remedial,
        key="q_remedial"
    )

    if st.button("Responder Pregunta de NivelaciÃ³n", key="btn_remedial"):
        st.session_state.respuesta_remedial = seleccion_remedial

        if seleccion_remedial == respuesta_correcta_remedial:
            st.success("âœ… Â¡Muy bien! Has resuelto correctamente la ecuaciÃ³n de nivelaciÃ³n.")
            st.markdown(
                """
                <div style="font-size:50px; text-align:center;">
                    ğŸ…
                </div>
                <div style="text-align:center; font-weight:bold;">
                    Â¡Medalla lograda! Tu base en ecuaciones lineales estÃ¡ mÃ¡s sÃ³lida.
                </div>
                """,
                unsafe_allow_html=True
            )
            st.write(
                "Ahora estÃ¡s mejor preparado para volver a enfrentar ecuaciones cuadrÃ¡ticas. "
                "En una versiÃ³n extendida de esta app, podrÃ­amos devolverte a un nuevo conjunto de "
                "preguntas desafiantes segÃºn tu progreso."
            )
        else:
            st.error("âŒ La respuesta aÃºn no es correcta.")
            st.write(
                "Recordemos que para despejar **x** en una ecuaciÃ³n como **3x - 5 = 10**:\n"
                "1. Primero sumamos 5 a ambos lados: 3x = 15.\n"
                "2. Luego dividimos por 3: x = 5.\n\n"
                "IntÃ©ntalo nuevamente, pensando paso a paso en cÃ³mo dejar a **x** sola."
            )
