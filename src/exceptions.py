"""Excepciones personalizadas para el asistente de soporte al cliente.

Este módulo define una jerarquía de excepciones específicas del dominio
que facilitan el manejo de errores y proporcionan mensajes claros al usuario.
"""


class ErrorAsistenteSoporte(Exception):
    """Excepción base para todos los errores del asistente de soporte.

    Todas las excepciones personalizadas heredan de esta clase base,
    permitiendo capturar cualquier error del sistema con un solo except.

    Examples:
        try:
            # código del asistente
        except ErrorAsistenteSoporte as e:
            # captura cualquier error del sistema
    """

    pass


class APIError(ErrorAsistenteSoporte):
    """Error relacionado con la API externa (OpenAI).

    Se lanza cuando:
    - La API key no está configurada

    Examples:
        raise APIError("No se encontró OPENAI_API_KEY en las variables de entorno")
    """

    pass


class ValidationError(ErrorAsistenteSoporte):
    """Error de validación de datos o respuestas del modelo.

    Se lanza cuando:
    - La respuesta del modelo es None o inválida

    Examples:
        raise ValidationError("La respuesta del modelo no es válida")
    """

    pass


class InputError(ErrorAsistenteSoporte):
    """Error de entrada del usuario.

    Se lanza cuando:
    - El usuario no proporciona una consulta
    - La consulta está vacía o excede el límite de caracteres
    - Se detecta un prompt adversarial (intento de manipulación)

    Examples:
        raise InputError("No se agregó la consulta. Usa --query 'tu consulta aquí'")
        raise InputError("La consulta no puede estar vacía")
        raise InputError("Consulta bloqueada por seguridad: intento adversarial detectado")
    """

    pass
