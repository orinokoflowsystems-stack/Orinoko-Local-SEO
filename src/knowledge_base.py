"""
Base de conocimiento bilingüe (ES/EN) del motor de conversación.

El catálogo de servicios se carga dinámicamente desde un "perfil de
negocio" (archivo JSON en `data/businesses/`) seleccionado con la
variable de entorno `BUSINESS_PROFILE` (ver `config.py`). Esto permite
reutilizar el mismo motor de conversación para distintos verticales de
negocios de servicio local (vidrios y puertas, plomería, HVAC, etc.)
agregando solo un nuevo archivo de perfil, sin tocar código.

Los datos de contacto/horario del negocio (nombre, teléfono, correo,
área de servicio) siguen viniendo de `config.py` (variables de entorno),
ya que esos varían por instancia del negocio aunque compartan el mismo
perfil/vertical.
"""
import json
import os
from typing import Dict, List

from config import config

BUSINESS_PROFILES_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "businesses"
)


def _load_profile(profile_slug: str) -> Dict:
    path = os.path.join(BUSINESS_PROFILES_DIR, f"{profile_slug}.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


_PROFILE = _load_profile(config.BUSINESS_PROFILE)

# Identificadores estables usados como `service_id` en toda la app.
SERVICES: List[Dict] = _PROFILE["services"]
SERVICE_BY_ID = {s["id"]: s for s in SERVICES}


def services_list_text(lang: str) -> str:
    """Texto plano con la lista numerada de servicios en el idioma dado."""
    lines = []
    for i, s in enumerate(SERVICES, start=1):
        if lang == "en":
            lines.append(f"{i}. *{s['name_en']}* — {s['desc_en']}")
        else:
            lines.append(f"{i}. *{s['name_es']}* — {s['desc_es']}")
    return "\n".join(lines)


def service_name(service_id: str, lang: str) -> str:
    service = SERVICE_BY_ID.get(service_id)
    if not service:
        return service_id
    return service["name_en"] if lang == "en" else service["name_es"]


def business_info_text(lang: str) -> str:
    if lang == "en":
        return (
            f"*{config.BUSINESS_NAME}*\n"
            f"Website: {config.BUSINESS_WEBSITE}\n"
            f"Phone: {config.BUSINESS_PHONE}\n"
            f"Email: {config.BUSINESS_EMAIL}\n"
            f"Service area: {config.SERVICE_AREA}\n"
            f"Hours: {config.BUSINESS_HOURS}"
        )
    return (
        f"*{config.BUSINESS_NAME}*\n"
        f"Sitio web: {config.BUSINESS_WEBSITE}\n"
        f"Teléfono: {config.BUSINESS_PHONE}\n"
        f"Correo: {config.BUSINESS_EMAIL}\n"
        f"Área de servicio: {config.SERVICE_AREA}\n"
        f"Horario: {config.BUSINESS_HOURS}"
    )


WELCOME_TEXT = (
    f"👋 ¡Hola! Bienvenido/a a *{config.BUSINESS_NAME}*.\n"
    f"Hello! Welcome to *{config.BUSINESS_NAME}*.\n\n"
    "¿En qué idioma prefieres continuar? / Which language would you like to continue in?\n"
    "1️⃣ Español\n"
    "2️⃣ English"
)

MAIN_MENU_TEXT = {
    "es": (
        "¿Cómo puedo ayudarte hoy?\n"
        "1. Ver servicios\n"
        "2. Agendar una cita\n"
        "3. Horario y ubicación\n"
        "4. Hablar con un representante"
    ),
    "en": (
        "How can I help you today?\n"
        "1. View services\n"
        "2. Book an appointment\n"
        "3. Hours & location\n"
        "4. Talk to a representative"
    ),
}

HUMAN_HANDOFF_TEXT = {
    "es": (
        "Perfecto, un miembro de nuestro equipo te contactará pronto. "
        f"También puedes llamarnos directamente al {config.BUSINESS_PHONE}."
    ),
    "en": (
        "Great, a member of our team will reach out to you shortly. "
        f"You can also call us directly at {config.BUSINESS_PHONE}."
    ),
}

FALLBACK_TEXT = {
    "es": "No entendí tu mensaje 🙏. Escribe *menu* para ver las opciones disponibles.",
    "en": "Sorry, I didn't understand that 🙏. Type *menu* to see the available options.",
}
