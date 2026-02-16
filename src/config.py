"""Módulo de configuración para el asistente de soporte al cliente.

Maneja la carga de variables de entorno y configuración de la aplicación.
"""

import os
from dataclasses import dataclass
from dotenv import load_dotenv
from validator import validate_api_key


# Cargar variables de entorno al importar el módulo
load_dotenv()


@dataclass
class Config:
    """Configuración de la aplicación.

    Attributes:
        openai_api_key: API key de OpenAI.
        openai_model: Nombre del modelo a usar.
    """

    openai_api_key: str
    openai_model: str


def get_config() -> Config:
    """Crea y retorna una instancia de Config con valores del entorno.

    Returns:
        Instancia de Config validada y lista para usar.

    Raises:
        APIError: Si la API key no existe o es inválida.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    model_name = os.getenv("MODEL_NAME", "gpt-4o-mini")

    validate_api_key(api_key)

    return Config(openai_api_key=api_key, openai_model=model_name)
