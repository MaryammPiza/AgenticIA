# AWS Cloud Practitioner Assistant

Chatbot conversacional especializado **exclusivamente** en la certificación **AWS Cloud Practitioner (CLF-C02)**. Construido con Streamlit y Amazon Bedrock (modelo anthropic.claude-3-haiku), diseñado para estudiantes que se preparan para rendir el examen oficial de AWS.
Chatbot conversacional especializado **exclusivamente** en la certificación **AWS Cloud Practitioner (CLF-C02)**. Construido con Streamlit y Amazon Bedrock (modelo anthropic.claude-3-haiku), diseñado para estudiantes que se preparan para rendir el examen oficial de AWS.

---

## ¿Por qué AWS Cloud Practitioner?

Este asistente se especializó en **Cloud Practitioner (CLF-C02)** por ser la certificación de entrada al ecosistema AWS: es el punto de partida recomendado para cualquier persona sin experiencia previa en cloud, y cubre los fundamentos que sustentan todas las demás certificaciones.

---

## Stack tecnológico

| Componente | Tecnología |
|---|---|
| Frontend / UI | Streamlit |
| LLM | modelo anthropic.claude-3-haiku (vía Amazon Bedrock) |
| LLM | modelo anthropic.claude-3-haiku (vía Amazon Bedrock) |
| SDK cloud | boto3 |
| Variables de entorno | python-dotenv |
| Contenedor | Docker (multi-stage build) |

---

## Estructura del proyecto

```
.
├── back/
│   ├── agente.py           # Lógica del motor de IA y procesamiento
│   └── promts.py           # System prompts y configuración de mensajes
├── front/
│   └── app.py              # Interfaz de usuario con Streamlit
├── dockerfile              # Configuración de imagen multi-stage
├── .env                    # Variables de entorno (API Keys, etc.)
├── .dockerignore           # Archivos y carpetas excluidos del build
└── requirements.txt        # Dependencias de todo el proyecto
```

---

## Configuración

Crea un archivo `.env` en la raíz con tus credenciales de AWS:

```env
AWS_ACCESS_KEY_ID=tu_access_key
AWS_SECRET_ACCESS_KEY=tu_secret_key
AWS_SESSION_TOKEN=tu_session_token   # solo si usas credenciales temporales
AWS_REGION=us-east-1
MODEL_ID=anthropic.claude-3-haiku-20240307-v1:0
MODEL_ID=anthropic.claude-3-haiku-20240307-v1:0
```

---

## Ejecución local

```bash
# Instalar dependencias
pip install -r requirements.txt

# Correr la app
streamlit run app.py
```

El chatbot estará disponible en `http://localhost:8501`.

---

## Ejecución con Docker

```bash
# Build
docker build -t aws-agentic .

# Run (pasando variables de entorno desde .env)
docker run -p 8501:8501 --env-file .env aws-agentic
```

---

## Persistencia del historial

Para este ejemplo de manera sencilla se uso un componente de streamlit que permite guardar el historial en el locaslStarge de la pagina, ya para escabilidad y mas practicas a futuro se podria usar herramienta de persistencia en la nube.

---
