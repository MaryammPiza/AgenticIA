# AWS Cloud Practitioner Assistant

Chatbot conversacional especializado **exclusivamente** en la certificación **AWS Cloud Practitioner (CLF-C02)**. Construido con Streamlit y Amazon Bedrock (modelo anthropic.claude-3-haiku), diseñado para estudiantes que se preparan para rendir el examen oficial de AWS.

---

## ¿Por qué AWS Cloud Practitioner?

AWS ofrece más de 12 certificaciones distribuidas en distintos niveles y especialidades:

| Nivel | Certificaciones disponibles |
|---|---|
| Foundational | **Cloud Practitioner**, AI Practitioner |
| Associate | Solutions Architect, Developer, SysOps Administrator |
| Professional | Solutions Architect Pro, DevOps Engineer Pro |
| Specialty | Security, Networking, Database, ML, SAP, Media |

Este asistente se especializó en **Cloud Practitioner (CLF-C02)** por ser la certificación de entrada al ecosistema AWS: es el punto de partida recomendado para cualquier persona sin experiencia previa en cloud, y cubre los fundamentos que sustentan todas las demás certificaciones.

---

## Especialización: AWS Cloud Practitioner CLF-C02

El examen CLF-C02 evalúa 4 dominios con los siguientes pesos:

| Dominio | Contenido | Peso |
|---|---|---|
| 1 | Conceptos de la nube | 24% |
| 2 | Seguridad y cumplimiento | 30% |
| 3 | Tecnología y servicios de la nube | 34% |
| 4 | Facturación, precios y soporte | 12% |

El bot tiene conocimiento profundo de cada dominio:

**Dominio 1 — Conceptos de la nube**
- Modelos de despliegue: nube pública, privada e híbrida
- Beneficios del cloud: elasticidad, agilidad, economías de escala, alcance global
- Modelo de responsabilidad compartida AWS

**Dominio 2 — Seguridad y cumplimiento**
- IAM: usuarios, grupos, roles, políticas y MFA
- Servicios de seguridad: Shield, WAF, GuardDuty, Inspector, Macie
- Cifrado en reposo y en tránsito
- Marcos de cumplimiento: SOC 1/2/3, PCI-DSS, HIPAA, ISO 27001

**Dominio 3 — Tecnología y servicios**
- Cómputo: EC2, Lambda, ECS, Fargate, Elastic Beanstalk
- Almacenamiento: S3, EBS, EFS, S3 Glacier
- Bases de datos: RDS, Aurora, DynamoDB, Redshift, ElastiCache
- Redes: VPC, Route 53, CloudFront, Direct Connect, Transit Gateway
- Monitoreo y gobernanza: CloudWatch, CloudTrail, AWS Config, Trusted Advisor

**Dominio 4 — Facturación y soporte**
- Modelos de precios: On-Demand, Reserved Instances, Spot, Savings Plans
- AWS Free Tier y sus límites
- Herramientas: Cost Explorer, AWS Budgets, Pricing Calculator
- Planes de soporte: Basic, Developer, Business, Enterprise On-Ramp, Enterprise

---

## Stack tecnológico

| Componente | Tecnología |
|---|---|
| Frontend / UI | Streamlit |
| LLM | modelo anthropic.claude-3-haiku (vía Amazon Bedrock) |
| SDK cloud | boto3 |
| Variables de entorno | python-dotenv |
| Contenedor | Docker (multi-stage build) |

---

## Estructura del proyecto

```
.
├── app.py               # Aplicación principal Streamlit
├── promts.py            # System prompt y mensajes del asistente
├── requirements.txt     # Dependencias Python
├── dockerfile           # Imagen Docker multi-stage
├── .dockerignore        # Archivos excluidos del build
├── .env                 # Variables de entorno (no commitear)
└── historial_chat.json  # Historial persistido localmente (auto-generado)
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
```

> **Importante:** nunca subas el `.env` a un repositorio público. Está incluido en `.dockerignore` y debe agregarse a `.gitignore`.

---

## Ejecución local

```bash
# Instalar dependencias
pip install -r requirements.txt

# Correr la app
streamlit run app.py
```

La app estará disponible en `http://localhost:8501`.

---

## Ejecución con Docker

```bash
# Build
docker build -t aws-clf-assistant .

# Run (pasando variables de entorno desde .env)
docker run -p 8501:8501 --env-file .env aws-clf-assistant
```

---

## Persistencia del historial

El historial de conversación se guarda automáticamente en `historial_chat.json` al finalizar cada respuesta. Al recargar la app, el historial se restaura desde ese archivo. Para limpiar el historial, simplemente elimina el archivo.

---

## Requisitos previos

- Cuenta de AWS con acceso habilitado a **Amazon Bedrock**
- Acceso al modelo `modelo anthropic.claude-3-haiku` en la región configurada
- Python 3.11+ o Docker
