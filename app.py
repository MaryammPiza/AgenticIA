
import json
import os
import boto3
import streamlit as st 
from dotenv import load_dotenv

from promts import SYSTEM_PROMPT, WELCOME_MESSAGE

# Configuración inicial
load_dotenv()


if not st.user.get("is_logged_in", False):
    st.title("AWS Cloud Practitioner Assistant")
    st.write("Bienvenido. Para acceder al material de estudio y al chat, por favor inicia sesión.")
    
    if st.button("Iniciar sesión con Keycloak", type="primary"):
        st.login("keycloak")
    st.stop() 



st.set_page_config(page_title="AWS Assistant")
st.sidebar.title(f"Hola, {st.user.name}")
st.set_page_config(
    page_title="AWS Cloud Practitioner Assistant",
    layout="centered",
)
if st.sidebar.button("Cerrar Sesión"):
    st.logout()


st.title("AWS Cloud Practitioner Assistant")
st.caption("Especializado en la certificación CLF-C02")
st.markdown("---")

HISTORY_FILE = "historial_chat.json"


# Helpers

def cargar_historial() -> list:
    """Carga el historial de chat desde disco."""
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def guardar_historial(messages: list) -> None:
    """Persiste el historial de chat en disco."""
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)


def get_bedrock_client():
    """Retorna un cliente de Amazon Bedrock Runtime configurado."""
    return boto3.client(
        "bedrock-runtime",
        region_name=os.getenv("AWS_REGION"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        aws_session_token=os.getenv("AWS_SESSION_TOKEN"),
    )


def invocar_modelo(user_prompt: str) -> str:
    """Llama al modelo en Bedrock y retorna la respuesta como string."""
    client = get_bedrock_client()
    body = json.dumps({
        "messages": [
            {"role": "user", "content": f"{SYSTEM_PROMPT}\n\nUsuario: {user_prompt}"}
        ],
        "max_tokens": 1024,
        "temperature": 1.0,
    })
    response = client.invoke_model(
        modelId=os.getenv("MODEL_ID"),
        contentType="application/json",
        accept="application/json",
        body=body,
    )
    response_body = json.loads(response["body"].read())

    if "choices" in response_body:
        return response_body["choices"][0]["message"]["content"].strip()
    if "outputs" in response_body:
        return response_body["outputs"][0]["text"].strip()
    if "completion" in response_body:
        return response_body["completion"].strip()
    return str(response_body)


# Estado de sesión
if "messages" not in st.session_state:
    st.session_state.messages = cargar_historial()

# Mensaje de bienvenida si no hay historial
if not st.session_state.messages:
    st.chat_message("assistant").markdown(WELCOME_MESSAGE)

# Mostrar historial
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


if user_input := st.chat_input("Escribe tu pregunta sobre AWS Cloud Practitioner..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            try:
                answer = invocar_modelo(user_input)
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
                guardar_historial(st.session_state.messages)
            except boto3.exceptions.Boto3Error as e:
                st.error(f"Error de AWS: {e}")
                st.info("Verifica tus credenciales y que tengas acceso habilitado a Bedrock.")
            except Exception as e:  # noqa: BLE001
                st.error(f"Error inesperado: {e}")
