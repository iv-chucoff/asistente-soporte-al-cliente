import argparse
import sys
import time
from openai import OpenAI
import json
from exceptions import APIError, ValidationError, InputError
from logger import get_logger
from validator import validate_input, validate_response
from config import get_config
from prompts import system_prompt
from metrics import calculate_cost, ResponseMetrics
from datetime import datetime
from pathlib import Path
from dataclasses import asdict

# Configurar logging con colores
logger = get_logger(__name__)


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Asistente para agentes de soporte al cliente"
    )
    parser.add_argument(
        "--output-metrics",
        type=Path,
        default=Path("metrics/metrics.json"),
        help="Ruta de salida para guardar las métricas en formato JSON.",
    )
    parser.add_argument(
        "--output-response",
        type=Path,
        default=Path("responses/response.json"),
        help="Ruta de salida para guardar la respuesta del modelo en formato JSON.",
    )
    parser.add_argument(
        "--query",
        type=str,
        required=False,  # Validamos manualmente con excepciones
        help='Pregunta del usuario (ej: "Tengo problemas para entrar a mi cuenta")',
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.2,
        help="Temperatura del modelo (0.0-2.0)",
    )
    return parser.parse_args()


def save_metrics(metrics: ResponseMetrics, output: Path) -> Path:
    """Guarda las métricas en formato JSON en la ruta especificada.

    Args:
        metrics: Objeto con las métricas de la respuesta.
        output: Ruta donde guardar el archivo de métricas.

    Returns:
        Ruta del archivo guardado.
    """

    # Crear directorio si no existe
    output.parent.mkdir(parents=True, exist_ok=True)

    # Guardar métricas en JSON
    with open(output, "w", encoding="utf-8") as f:
        json.dump(asdict(metrics), f, indent=2, ensure_ascii=False)

    logger.info(f"Métricas guardadas en: {output}")

    return output


def save_response(result: dict, output: Path) -> Path:
    """Guarda la respuesta del modelo en formato JSON en la ruta especificada.

    Args:
        result: Diccionario con la respuesta del modelo.
        output: Ruta donde guardar el archivo de respuesta.

    Returns:
        Ruta del archivo guardado.
    """
    # Crear directorio si no existe
    output.parent.mkdir(parents=True, exist_ok=True)

    # Guardar respuesta en JSON
    with open(output, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    logger.info(f"Respuesta guardada en: {output}")

    return output


def generate_response(user_query: str, temperature: float) -> dict:
    """Llama a OpenAI con el query del usuario."""

    # Obtener y validar configuración
    config = get_config()

    client = OpenAI(api_key=config.openai_api_key)

    logger.info(
        "Solicitando la consulta al modelo: %s (temperature=%.2f)",
        config.openai_model,
        temperature,
    )

    start_time = time.perf_counter()

    response = client.chat.completions.create(
        model=config.openai_model,
        temperature=temperature,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": system_prompt()},
            {"role": "user", "content": user_query},
        ],
    )

    validate_response(response)

    latency = time.perf_counter() - start_time

    # Extraer y parsear respuesta
    content = response.choices[0].message.content
    result = json.loads(content)  # ← Parsear el JSON string a diccionario

    logger.info("Respuesta del modelo: %s", json.dumps(result, ensure_ascii=False))

    # Calculate metrics
    usage = response.usage
    cost = calculate_cost(
        config.openai_model, usage.prompt_tokens, usage.completion_tokens
    )

    metrics = ResponseMetrics(
        model=config.openai_model,
        temperature=temperature,
        prompt_tokens=usage.prompt_tokens,
        completion_tokens=usage.completion_tokens,
        total_tokens=usage.total_tokens,
        estimated_cost_usd=cost,
        latency_seconds=latency,
        timestamp=datetime.now().isoformat(),
    )

    logger.info(
        "Respuesta generada exitosamente: %d tokens, $%.6f USD, %.2fs",
        usage.total_tokens,
        cost,
        latency,
    )

    return result, metrics


def main():
    """Función principal."""
    args = parse_args()

    # Validar entrada
    validate_input(args.query, args.temperature)

    logger.info(f"Consulta recibida: {args.query}")

    # Generar respuesta
    result, metrics = generate_response(
        user_query=args.query, temperature=args.temperature
    )

    # Guardar métricas y respuesta
    save_metrics(metrics=metrics, output=args.output_metrics)
    save_response(result=result, output=args.output_response)


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        logger.error(f"Error de entrada: {e}")
        sys.exit(1)
    except ValidationError as e:
        logger.error(f"Error de validación: {e}")
        sys.exit(1)
    except APIError as e:
        logger.error(f"Error de API: {e}")
        sys.exit(1)
    except Exception as e:
        logger.exception("Error inesperado")
        sys.exit(1)
