from dataclasses import dataclass
from logger import get_logger

logger = get_logger(__name__)


@dataclass
class ResponseMetrics:
    """Métricas capturadas durante la generación de respuesta del asistente.

    Attributes:
        model: Nombre del modelo de OpenAI (ej: "gpt-4o-mini").
        temperature: Parámetro de temperatura usado.
        prompt_tokens: Número de tokens en el prompt.
        completion_tokens: Número de tokens en la respuesta.
        total_tokens: Total de tokens (prompt + respuesta).
        estimated_cost_usd: Costo estimado en USD según precios del modelo.
        latency_seconds: Tiempo que tomó generar la respuesta (segundos).
        timestamp: Timestamp ISO 8601 de la generación.
    """

    model: str
    temperature: float
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    estimated_cost_usd: float
    latency_seconds: float
    timestamp: str


# Source: https://developers.openai.com/api/docs/pricing
MODEL_PRICING = {
    "gpt-4o": {
        "prompt": 2.50,
        "completion": 10.00,
    },
    "gpt-4o-mini": {
        "prompt": 0.150,
        "completion": 0.600,
    },
}


def calculate_cost(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    """Calculates estimated cost based on OpenAI pricing.

    Args:
        model: OpenAI model name (e.g., "gpt-4o-mini").
        prompt_tokens: Number of tokens in the prompt.
        completion_tokens: Number of tokens in the completion.

    Returns:
        Estimated cost in USD. Returns 0.0 if model pricing is unknown.

    Examples:
        >>> cost = calculate_cost("gpt-4o-mini", 1000, 500)
        >>> cost
        0.00045
        >>> # (1000 * 0.150 + 500 * 0.600) / 1_000_000
    """
    if model not in MODEL_PRICING:
        logger.warning(
            f"Unknown model '{model}', cannot estimate cost. "
            f"Known models: {list(MODEL_PRICING.keys())}"
        )
        return 0.0

    pricing = MODEL_PRICING[model]
    prompt_cost = (prompt_tokens * pricing["prompt"]) / 1_000_000
    completion_cost = (completion_tokens * pricing["completion"]) / 1_000_000
    total_cost = prompt_cost + completion_cost

    logger.info(
        f"Cálculo de costo para {model}: "
        f"prompt={prompt_tokens} tokens (${prompt_cost:.6f}), "
        f"completion={completion_tokens} tokens (${completion_cost:.6f}), "
        f"total=${total_cost:.6f}"
    )

    return total_cost
