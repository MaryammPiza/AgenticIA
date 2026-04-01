import json
import os
import boto3
import streamlit as st 
from dotenv import load_dotenv
from streamlit_local_storage import LocalStorage

from promts import SYSTEM_PROMPT, WELCOME_MESSAGE

# -----------------------------
# CONFIGURACIÓN
# -----------------------------
load_dotenv()
localS = LocalStorage()

st.set_page_config(
    page_title="AWS Cloud Practitioner Assistant",
    layout="centered",
)

st.title("AWS Cloud Practitioner Assistant")
st.caption("Especializado en la certificación CLF-C02")
st.markdown("---")

# -----------------------------
# BEDROCK CLIENT
# -----------------------------
def get_bedrock_client():
    return boto3.client(
        "bedrock-runtime",
        region_name=os.getenv("AWS_REGION"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        aws_session_token=os.getenv("AWS_SESSION_TOKEN"),
    )

def invocar_modelo(messages) -> str:
    client = get_bedrock_client()

    # Construir el historial para el modelo, sin incluir 'system' como rol
    model_messages = []
    for i, msg in enumerate(messages):
        if msg["role"] in ("user", "assistant"):
            # Al primer mensaje de usuario, anteponer el SYSTEM_PROMPT
            if i == 0 and msg["role"] == "user":
                model_messages.append({
                    "role": "user",
                    "content": f"{SYSTEM_PROMPT}\n\n{msg['content']}"
                })
            else:
                model_messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })

    body = json.dumps({
        "anthropic_version": "bedrock-2023-05-31",
        "messages": model_messages,
        "max_tokens": 1024,
        "temperature": 0.7,
    })

    response = client.invoke_model(
        modelId=os.getenv("MODEL_ID"),
        contentType="application/json",
        accept="application/json",
        body=body,
    )

    response_body = json.loads(response["body"].read())

    # Claude (Anthropic)
    if "content" in response_body and isinstance(response_body["content"], list):
        texts = [
            block["text"]
            for block in response_body["content"]
            if block.get("type") == "text"
        ]
        return "\n\n".join(texts).strip()

    # Otros formatos
    if "choices" in response_body:
        return response_body["choices"][0]["message"]["content"].strip()

    if "outputs" in response_body:
        return response_body["outputs"][0]["text"].strip()

    if "completion" in response_body:
        return response_body["completion"].strip()

    return str(response_body)

# -----------------------------
# HISTORIAL (LOCAL STORAGE)
# -----------------------------
if "messages" not in st.session_state:
    saved = localS.getItem("chat_history")

    if saved:
        st.session_state.messages = saved
    else:
        st.session_state.messages = []

# -----------------------------
# BOTÓN LIMPIAR
# -----------------------------
if st.sidebar.button("🗑️ Limpiar historial"):
    st.session_state.messages = []
    localS.deleteItem("chat_history")
    st.rerun()

# -----------------------------
# MENSAJE BIENVENIDA
# -----------------------------
if not st.session_state.messages:
    st.chat_message("assistant").markdown(WELCOME_MESSAGE)

# -----------------------------
# MOSTRAR HISTORIAL
# -----------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------------
# INPUT USUARIO
# -----------------------------
if user_input := st.chat_input("Escribe tu pregunta sobre AWS Cloud Practitioner..."):
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            try:
                # Pasar el historial completo de mensajes al modelo
                answer = invocar_modelo(st.session_state.messages)

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                # 🔥 GUARDAR EN LOCAL STORAGE
                localS.setItem("chat_history", st.session_state.messages)

            except boto3.exceptions.Boto3Error as e:
                st.error(f"Error de AWS: {e}")
                st.info("Verifica tus credenciales y acceso a Bedrock.")

            except Exception as e:
                st.error(f"Error inesperado: {e}")