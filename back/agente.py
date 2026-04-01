import json
import os
import boto3
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Importar prompts
from promts import SYSTEM_PROMPT

#cliente de aws usando bedrock
def get_bedrock_client():
    return boto3.client(
        "bedrock-runtime",
        region_name=os.getenv("AWS_REGION"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        aws_session_token=os.getenv("AWS_SESSION_TOKEN"),
    )


#
def invocar_modelo(messages: list):
    client = get_bedrock_client()

    # filtrar y validar el historial anterior
    model_messages = []
    last_role = None

    #ciclo que recorre el historial y limpia las conversaciones
    for msg in messages:
        # solo procesar si el rol es diferente al anterior (evita duplicados)
        if msg["role"] in ("user", "assistant") and msg["role"] != last_role:
            model_messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
            last_role = msg["role"]

    #contruccion de la peticion que se le va enviar al bot en este caso adaptado al modelo de antropic
    body_dict = {
        "anthropic_version": "bedrock-2023-05-31",
        "messages": model_messages,
        "system": SYSTEM_PROMPT,  # <--- ¡ESTA ES LA CLAVE!
        "max_tokens": 1024,
        "temperature": 0.7,
    }

    #conversiona json para enviar mensaje a aws
    body = json.dumps(body_dict)

    try:
        #se llama al modelo y se recibe la respuesta texto por texto poco a poco (streaming)
        response = client.invoke_model_with_response_stream(
            modelId=os.getenv("MODEL_ID"),
            contentType="application/json",
            accept="application/json",
            body=body,
        )

        for event in response.get("body"):
            chunk = json.loads(event.get("chunk").get("bytes"))
            if chunk.get("type") == "content_block_delta":
                yield chunk.get("delta", {}).get("text", "")
                
    except Exception as e:
        yield f"Error en el stream: {str(e)}"