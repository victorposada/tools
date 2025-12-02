#!/usr/bin/env python3
"""
Script para probar webhooks entrantes de Slack.
Carga la URL del webhook desde un archivo .env
"""

import os
import sys
import json
import requests
from dotenv import load_dotenv


def load_config():
    """Carga las variables de entorno desde el archivo .env"""
    load_dotenv()

    webhook_url = os.getenv('SLACK_WEBHOOK_URL')

    if not webhook_url:
        print("Error: SLACK_WEBHOOK_URL no está configurada en el archivo .env")
        sys.exit(1)

    return webhook_url


def send_simple_message(webhook_url, message):
    """Envía un mensaje simple al webhook de Slack"""
    payload = {
        "text": message
    }

    response = requests.post(webhook_url, json=payload)

    if response.status_code == 200:
        print(f"✓ Mensaje enviado exitosamente: {message}")
    else:
        print(f"✗ Error al enviar mensaje: {response.status_code} - {response.text}")

    return response


def send_formatted_message(webhook_url):
    """Envía un mensaje con formato enriquecido"""
    payload = {
        "blocks": [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": "Prueba de Webhook"
                }
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": "Este es un mensaje de prueba con *formato enriquecido*.\n\n• Lista 1\n• Lista 2\n• Lista 3"
                }
            },
            {
                "type": "divider"
            },
            {
                "type": "section",
                "fields": [
                    {
                        "type": "mrkdwn",
                        "text": "*Estado:*\nActivo"
                    },
                    {
                        "type": "mrkdwn",
                        "text": "*Prioridad:*\nAlta"
                    }
                ]
            }
        ]
    }

    response = requests.post(webhook_url, json=payload)

    if response.status_code == 200:
        print("✓ Mensaje formateado enviado exitosamente")
    else:
        print(f"✗ Error al enviar mensaje formateado: {response.status_code} - {response.text}")

    return response


def send_notification(webhook_url, title, message, level="info"):
    """Envía una notificación con un nivel específico"""
    colors = {
        "info": "#36a64f",
        "warning": "#ff9900",
        "error": "#ff0000"
    }

    payload = {
        "attachments": [
            {
                "color": colors.get(level, "#36a64f"),
                "title": title,
                "text": message,
                "footer": "Test Webhook",
                "ts": 1234567890
            }
        ]
    }

    response = requests.post(webhook_url, json=payload)

    if response.status_code == 200:
        print(f"✓ Notificación [{level}] enviada exitosamente: {title}")
    else:
        print(f"✗ Error al enviar notificación: {response.status_code} - {response.text}")

    return response


def main():
    """Función principal"""
    print("=== Probando Webhook de Slack ===\n")

    # Cargar configuración
    webhook_url = load_config()
    print(f"Webhook URL cargada: {webhook_url[:50]}...\n")

    # Prueba 1: Mensaje simple
    print("1. Enviando mensaje simple...")
    send_simple_message(webhook_url, "¡Hola desde el script de prueba!")

    print()

    # Prueba 2: Mensaje formateado
    print("2. Enviando mensaje con formato enriquecido...")
    send_formatted_message(webhook_url)

    print()

    # Prueba 3: Notificaciones
    print("3. Enviando notificaciones...")
    send_notification(webhook_url, "Información", "Esta es una notificación informativa", "info")
    send_notification(webhook_url, "Advertencia", "Esta es una advertencia", "warning")
    send_notification(webhook_url, "Error", "Este es un error", "error")

    print("\n=== Pruebas completadas ===")


if __name__ == "__main__":
    main()
