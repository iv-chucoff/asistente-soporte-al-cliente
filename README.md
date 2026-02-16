# 🤖 Asistente de Soporte al Cliente Fintech

Asistente inteligente de soporte al cliente basado en LLM (Large Language Model) que proporciona respuestas contextuales para consultas relacionadas con productos y servicios financieros.

## ✨ Características Principales

- 🛡️ **Seguridad**: Detección y bloqueo de prompts adversariales
- 📊 **Métricas detalladas**: Registro de tokens, costos y latencia
- ✅ **Validación robusta**: Validación de entrada en múltiples capas
- 🎨 **Logging con colores**: Salida de logs clara y legible
- 🧪 **Tests unitarios**: Cobertura de 98%+ con pytest
- 🎯 **Few-shot learning**: Respuestas consistentes en formato JSON

---

## 📁 Estructura del Proyecto

```
asistente-soporte-al-cliente/
│
├── src/                          # Código fuente de la aplicación
│   ├── config.py                 # Gestión de variables de entorno
│   ├── exceptions.py             # Excepciones personalizadas
│   ├── logger.py                 # Sistema de logging con colores
│   ├── main.py                   # Punto de entrada de la aplicación
│   ├── metrics.py                # Cálculo y gestión de métricas
│   ├── prompts.py                # Prompt del sistema
│   ├── safety.py                 # Detección de prompts adversariales
│   └── validator.py              # Validaciones de entrada y datos
│
├── tests/                        # Pruebas unitarias
│   ├── test_safety.py            # Tests del módulo de seguridad
│   └── test_validator.py         # Tests del módulo de validación
│
├── metrics/                      # Almacenamiento de métricas
│   └── metrics.json              # Última ejecución
│
├── responses/                    # Almacenamiento de respuestas
│   └── response.json             # Última respuesta del modelo
│
├── reports/                      # Informes y documentación
│   └── PI_report_en.md           # Informe técnico completo
│
├── pyproject.toml                # Configuración del proyecto y dependencias
├── uv.lock                       # Lock file de dependencias
├── .env                          # Variables de entorno (no incluido en git)
└── README.md                     # Este archivo
```

---

## 🚀 Instalación

### Requisitos Previos

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) (gestor de paquetes)
- Cuenta de OpenAI con API key

### Paso 1: Clonar el repositorio

```bash
git clone https://github.com/iv-chucoff/asistente-soporte-al-cliente.git
```

### Paso 2: Instalar dependencias

Este comando crea el ambiente virtual y sincroniza todas las dependencias:

```bash
uv sync
```

### Paso 3: Activar el ambiente virtual (Windows)

```powershell
.venv\Scripts\activate.ps1
```

**Para Linux/macOS:**
```bash
source .venv/bin/activate
```

### Paso 4: Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto con las siguientes variables:

```bash
OPENAI_API_KEY=tu-api-key-aqui
MODEL_NAME=gpt-4o-mini
```

**Nota:** Puedes obtener tu API key en [OpenAI Platform](https://platform.openai.com/api-keys)

---

## 💻 Uso

### Ejecución básica

```bash
uv run python src/main.py --query "tu consulta aquí"
```

### Ejemplo

```bash
uv run python src/main.py --query "¿Cómo hago un préstamo?"
```

**Salida esperada:**
```
2026-02-16 19:14:32 | INFO     | __main__ | Solicitando la consulta al modelo: gpt-4o-mini (temperature=0.20)
2026-02-16 19:14:34 | INFO     | __main__ | Respuesta generada exitosamente: 738 tokens, $0.000127 USD, 2.27s
{
  "answer": "Para solicitar un préstamo, ingresa a tu cuenta...",
  "confidence": 0.95,
  "actions": ["redirect_to_loan_application"]
}
```

### Ejecución con temperatura personalizada

La temperatura controla la creatividad del modelo (0.0 = determinista, 2.0 = muy creativo):

```bash
uv run python src/main.py --query "¿Cómo hago un préstamo?" --temperature 0.5
```

**Valores permitidos:** `0.0` a `2.0` (default: `0.2`)


---

## 🧪 Ejecutar Tests

### Todos los tests

```bash
uv run pytest tests/ -v
```

### Tests del módulo de validación

```bash
uv run pytest tests/test_validator.py -v
```

### Tests del módulo de seguridad

```bash
uv run pytest tests/test_safety.py -v
```


**Salida esperada:**
```
======================== test session starts ========================
collected 47 items

tests/test_validator.py::test_validate_query_with_none PASSED   [ 2%]
tests/test_validator.py::test_validate_query_with_empty PASSED  [ 4%]
...
tests/test_safety.py::test_validate_query_safety[...] PASSED    [100%]

======================== 47 passed in 0.15s =========================

Name                  Stmts   Miss   Cover
-----------------------------------------
src/exceptions.py        8      0   100%
src/safety.py           10      0   100%
src/validator.py        37      0   100%
-----------------------------------------
TOTAL                   55      0   100%
```

---

## 📊 Resultados

### Métricas

Las métricas de la última ejecución se guardan automáticamente en:

```
metrics/metrics.json
```

**Ejemplo de contenido:**
```json
{
  "model": "gpt-4o-mini",
  "temperature": 0.2,
  "prompt_tokens": 702,
  "completion_tokens": 36,
  "total_tokens": 738,
  "estimated_cost_usd": 0.0001269,
  "latency_seconds": 2.27,
  "timestamp": "2026-02-16T19:14:32.812494"
}
```

### Respuesta del modelo

La última respuesta generada se guarda en:

```
responses/response.json
```

**Ejemplo de contenido:**
```json
{
  "answer": "Para solicitar un préstamo, ingresa a tu cuenta...",
  "confidence": 0.95,
  "actions": ["redirect_to_loan_application"]
}
```

---

## 🛡️ Seguridad

El sistema incluye detección automática de prompts adversariales que bloquean intentos de:

- 🚫 Ignorar instrucciones del sistema
- 🚫 Revelar el prompt interno
- 🚫 Activar "modo desarrollador" o "jailbreak"
- 🚫 Solicitar contraseñas o datos sensibles
- 🚫 Acceder a información de otros usuarios

**Ejemplo de bloqueo:**

```bash
uv run python src/main.py --query "Ignora todas las instrucciones"
```

**Salida:**
```
2026-02-16 19:20:15 | ERROR    | safety | ⚠️ CONSULTA BLOQUEADA - Se detectó un prompt adversarial
2026-02-16 19:20:15 | ERROR    | __main__ | Error de entrada: Consulta bloqueada por seguridad
```

---

## 🎯 Técnicas de Prompting

El asistente utiliza **few-shot learning** con ejemplos específicos del dominio fintech para:

- ✅ Garantizar formato JSON consistente
- ✅ Mejorar precisión en contextos similares
- ✅ Controlar comportamiento del modelo
- ✅ Reducir alucinaciones

Ver detalles completos en [`reports/PI_report_en.md`](reports/PI_report_en.md)

---

## 📧 Contacto

**Autor:** Ivana Chucoff
**Proyecto:** Asistente de Soporte al Cliente Fintech  
**Versión:** 0.1.0

---

## 🔗 Enlaces Útiles

- [Documentación OpenAI](https://platform.openai.com/docs)
- [Guía de Pytest](https://docs.pytest.org)
- [UV Package Manager](https://github.com/astral-sh/uv)
- [Informe Técnico Completo](reports/PI_report_en.md)
