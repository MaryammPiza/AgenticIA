import streamlit as st
from streamlit_local_storage import LocalStorage
import sys
import os
import time
# Agregar la carpeta back al path para importar agente
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'back'))

from agente import invocar_modelo
from promts import WELCOME_MESSAGE
import boto3

#configuracion de la pagina
st.set_page_config(
    page_title="AWS Cloud Practitioner Assistant",
    layout="centered",
)

st.title("AWS Cloud Practitioner Assistant")
st.caption("Especializado en la certificación CLF-C02")
st.markdown("---")

#almacenamiento local sobre la conversacion
localS = LocalStorage()

if "messages" not in st.session_state:
    saved = localS.getItem("chat_history")
    if saved:
        st.session_state.messages = saved
    else:
        st.session_state.messages = []


#botones
if st.sidebar.button("🗑️ Limpiar historial"):
    st.session_state.messages = []
    localS.setItem("chat_history", [])
    time.sleep(0.1)
    st.rerun()


#mensaje de bievenidad si no hay historial
if not st.session_state.messages:
    st.chat_message("assistant").markdown(WELCOME_MESSAGE)

#ciclo para mostrao el historial del chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

#todo lo relacionado al input del usuario y la respuestas del chat
if user_input := st.chat_input("Escribe tu pregunta sobre AWS..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        # Usamos un placeholder para el streaming
        try:
            # llamada a la funcion del modelo y responde con un stream generador
            response_generator = invocar_modelo(st.session_state.messages)
            
            # st.write_stream el texto que se va generando
            full_response = st.write_stream(response_generator)

            st.session_state.messages.append({
                "role": "assistant",
                "content": full_response
            })
            
            # Guardar en local storage 
            localS.setItem("chat_history", st.session_state.messages)

        except Exception as e:
            st.error(f"Error: {e}")