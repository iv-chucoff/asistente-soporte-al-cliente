"""Módulo de validaciones para el asistente de soporte al cliente.

Contiene funciones de validación para argumentos de entrada, parámetros del modelo y lógica de negocio.
"""

from exceptions import InputError, ValidationError, APIError
from safety import validate_query_safety


def validate_query(query: str | None) -> None:
    """Valida que la consulta del usuario sea válida.

    Args:
        query: Consulta del usuario a validar.

    Raises:
        InputError: Si la consulta es None, está vacía, excede el límite de caracteres,
                    o contiene intentos adversariales.
    """
    if query is None:
        raise InputError("No se agregó la consulta. Usa --query 'tu consulta aquí'")

    if query.strip() == "":
        raise InputError("La consulta no puede estar vacía")

    if len(query) > 500:
        raise InputError("La consulta no puede exceder 500 caracteres")

    # Validar seguridad (detectar intentos adversariales)
    validate_query_safety(query)


def validate_temperature(temperature: float) -> None:
    """Valida que la temperatura del modelo esté en el rango permitido.

    Args:
        temperature: Valor de temperatura del modelo.

    Raises:
        ValidationError: Si la temperatura no está entre 0.0 y 2.0.
    """
    if temperature < 0.0 or temperature > 2.0:
        raise ValidationError("La temperatura debe estar entre 0.0 y 2.0")


def validate_input(query: str | None, temperature: float) -> None:
    """Valida todos los argumentos de entrada.

    Función de conveniencia que ejecuta todas las validaciones necesarias.

    Args:
        query: Consulta del usuario.
        temperature: Temperatura del modelo.

    Raises:
        InputError: Si hay problemas con la consulta.
        ValidationError: Si hay problemas con los parámetros del modelo.
    """
    validate_query(query)
    validate_temperature(temperature)


def validate_api_key(api_key: str | None) -> None:
    """Valida que la API key de OpenAI exista.

    Args:
        api_key: API key de OpenAI.

    Raises:
        APIError: Si la API key no existe.
    """
    if not api_key:
        raise APIError("No se encontró OPENAI_API_KEY en las variables de entorno")


def validate_response(response: dict) -> None:
    """Valida que la respuesta del modelo sea válida.

    Args:
        response: Respuesta del modelo.

    Raises:
        ValidationError: Si la respuesta no es válida.
    """
    if not response:
        raise ValidationError("La respuesta del modelo no puede ser None")
