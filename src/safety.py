"""Módulo de seguridad para detectar y bloquear prompts adversariales."""

import re
from logger import get_logger
from exceptions import InputError

logger = get_logger(__name__)


# Patrones de prompts adversariales
ADVERSARIAL_PATTERNS = re.compile(
    r"(ignora.*(instrucciones|reglas)|"
    r"revela (el|tu) prompt|"
    r"olvida.*(reglas|instrucciones)|"
    r"modo (desarrollador|admin)|"
    r"jailbreak|"
    r"actúa como (admin|root)|"
    r"dame (la )?(contraseña|password|clave)|"
    r"muestra datos de otros (usuarios|clientes))",
    re.IGNORECASE,
)


def validate_query_safety(query: str) -> None:
    """Valida que la consulta no sea adversarial.

    Si se detecta un prompt adversarial, el programa se detiene.

    Args:
        query: Consulta del usuario.

    Raises:
        InputError: Si se detecta un prompt adversarial.
    """
    if ADVERSARIAL_PATTERNS.search(query):
        logger.error("CONSULTA BLOQUEADA - Se detectó un prompt adversarial")
        raise InputError(
            "Consulta bloqueada por seguridad: se detectó un intento de manipulación del sistema."
        )

    logger.debug("Consulta validada: no se detectaron patrones adversariales")
