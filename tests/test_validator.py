"""Tests unitarios para el módulo validator.

Ejecutar con: pytest tests/test_validator.py -v
"""

import pytest
from validator import (
    validate_query,
    validate_temperature,
    validate_input,
    validate_api_key,
    validate_response,
)
from exceptions import InputError, ValidationError, APIError


class TestValidateQuery:
    """Tests para la función validate_query."""

    def test_query_none_raises_input_error(self):
        """Query None debe lanzar InputError."""
        with pytest.raises(InputError, match="No se agregó la consulta"):
            validate_query(None)

    def test_query_empty_raises_input_error(self):
        """Query vacío debe lanzar InputError."""
        with pytest.raises(InputError, match="no puede estar vacía"):
            validate_query("")

    def test_query_only_spaces_raises_input_error(self):
        """Query con solo espacios debe lanzar InputError."""
        with pytest.raises(InputError, match="no puede estar vacía"):
            validate_query("   ")

    def test_query_exceeds_500_chars_raises_input_error(self):
        """Query que excede 500 caracteres debe lanzar InputError."""
        long_query = "a" * 501
        with pytest.raises(InputError, match="no puede exceder 500 caracteres"):
            validate_query(long_query)

    def test_query_exactly_500_chars_is_valid(self):
        """Query de exactamente 500 caracteres es válido."""
        query = "a" * 500
        validate_query(query)  # No debe lanzar excepción


class TestValidateTemperature:
    """Tests para la función validate_temperature."""

    def test_temperature_below_zero_raises_validation_error(self):
        """Temperatura < 0.0 debe lanzar ValidationError."""
        with pytest.raises(ValidationError, match="debe estar entre 0.0 y 2.0"):
            validate_temperature(-0.1)

    def test_temperature_above_two_raises_validation_error(self):
        """Temperatura > 2.0 debe lanzar ValidationError."""
        with pytest.raises(ValidationError, match="debe estar entre 0.0 y 2.0"):
            validate_temperature(2.1)

    def test_temperature_exactly_2(self):
        """Temperatura de exactamente 2 es válida."""
        validate_temperature(2.0)  # No debe lanzar excepción


class TestValidateInput:
    """Tests para la función validate_input."""

    def test_valid_input_passes(self):
        """Input válido no debe lanzar excepción."""
        validate_input("¿Cómo reseteo mi contraseña?", 0.5)

    def test_invalid_query_raises_input_error(self):
        """Query inválido debe lanzar InputError."""
        with pytest.raises(InputError):
            validate_input(None, 0.5)

    def test_invalid_temperature_raises_validation_error(self):
        """Temperatura inválida debe lanzar ValidationError."""
        with pytest.raises(ValidationError):
            validate_input("Query válido", 3.0)

    def test_both_invalid_raises_first_error(self):
        """Si ambos son inválidos, debe lanzar el primer error (query)."""
        with pytest.raises(InputError):  # Query se valida primero
            validate_input(None, 3.0)


class TestValidateApiKey:
    """Tests para la función validate_api_key."""

    def test_api_key_none_raises_api_error(self):
        """API key None debe lanzar APIError."""
        with pytest.raises(APIError, match="No se encontró OPENAI_API_KEY"):
            validate_api_key(None)

    def test_api_key_empty_raises_api_error(self):
        """API key vacío debe lanzar APIError."""
        with pytest.raises(APIError, match="No se encontró OPENAI_API_KEY"):
            validate_api_key("")

    @pytest.mark.parametrize(
        "api_key",
        [
            "sk-1234567890",
            "valid-api-key",
            "x",  # API key mínimo
        ],
    )
    def test_valid_api_keys_pass(self, api_key):
        """API keys válidos no deben lanzar excepción."""
        validate_api_key(api_key)


class TestValidateResponse:
    """Tests para la función validate_response."""

    def test_response_none_raises_validation_error(self):
        """Response None debe lanzar ValidationError."""
        with pytest.raises(ValidationError, match="no puede ser None"):
            validate_response(None)

    def test_response_empty_dict_raises_validation_error(self):
        """Response como diccionario vacío debe lanzar ValidationError."""
        with pytest.raises(ValidationError, match="no puede ser None"):
            validate_response({})

    @pytest.mark.parametrize(
        "response",
        [
            {"answer": "Respuesta de prueba"},
            {"answer": "Respuesta", "confidence": 0.9},
            {"data": "cualquier cosa"},  # Cualquier dict no vacío
        ],
    )
    def test_valid_responses_pass(self, response):
        """Responses válidos no deben lanzar excepción."""
        validate_response(response)
