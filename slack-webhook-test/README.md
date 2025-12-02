# Slack Webhook Test

Script de Python para probar webhooks entrantes de Slack.

## Requisitos

- Python 3.6 o superior
- pip (gestor de paquetes de Python)

## Configuración

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

O instalar las dependencias manualmente:

```bash
pip install requests python-dotenv
```

### 2. Configurar el webhook

1. Copia el archivo de ejemplo:
   ```bash
   cp .env.example .env
   ```

2. Edita el archivo `.env` y añade tu URL de webhook de Slack:
   ```
   SLACK_WEBHOOK_URL=https://hooks.slack.com/services/TU/WEBHOOK/URL
   ```

### 3. Obtener tu Webhook URL de Slack

1. Ve a [https://api.slack.com/apps](https://api.slack.com/apps)
2. Selecciona tu app o crea una nueva
3. En el menú lateral, ve a "Incoming Webhooks"
4. Activa los webhooks entrantes
5. Haz clic en "Add New Webhook to Workspace"
6. Selecciona el canal donde quieres recibir los mensajes
7. Copia la URL del webhook que se genera

## Uso

Ejecuta el script:

```bash
python test_webhook.py
```

El script enviará tres tipos de mensajes de prueba:
1. Un mensaje simple
2. Un mensaje con formato enriquecido (bloques)
3. Notificaciones con diferentes niveles (info, warning, error)

## Estructura del proyecto

```
slack-webhook-test/
├── test_webhook.py      # Script principal
├── requirements.txt     # Dependencias de Python
├── .env.example        # Plantilla de configuración
├── .env               # Tu configuración (ignorado por git)
└── README.md          # Este archivo
```

## Funciones disponibles

El script incluye las siguientes funciones que puedes usar:

- `send_simple_message(webhook_url, message)`: Envía un mensaje de texto simple
- `send_formatted_message(webhook_url)`: Envía un mensaje con bloques de formato enriquecido
- `send_notification(webhook_url, title, message, level)`: Envía una notificación con colores (info, warning, error)

## Personalización

Puedes modificar el script `test_webhook.py` para:
- Añadir tus propios tipos de mensajes
- Cambiar el formato de los bloques
- Integrar con otros sistemas

## Notas de seguridad

- El archivo `.env` contiene información sensible y está incluido en `.gitignore`
- Nunca compartas tu webhook URL públicamente
- Si tu webhook URL se compromete, regénralo desde la configuración de Slack
