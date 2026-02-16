# Informe del Proyecto: Asistente de Soporte al Cliente Fintech

**Fecha:** 16 de febrero de 2026  
**Versión:** 0.1.0  
**Autor:** Ivana Chucoff

---

## 1. Visión de Arquitectura

### 1.1 Estructura del Proyecto

El proyecto está organizado en una arquitectura modular que separa responsabilidades de manera clara:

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
│   └── PI_report_en.md           # Este informe
│
├── pyproject.toml                # Configuración del proyecto y dependencias
├── uv.lock                       # Lock file de dependencias
└── README.md                     # Documentación principal
```

### 1.2 Módulos Principales

#### **config.py**
Gestiona la carga de variables de entorno necesarias para la aplicación, específicamente:
- `OPENAI_API_KEY`: Clave de API para OpenAI
- `MODEL_NAME`: Nombre del modelo a utilizar (default: `gpt-4o-mini`)


#### **exceptions.py**
Define una jerarquía de excepciones personalizadas para el manejo de errores del sistema:

- **`ErrorAsistenteSoporte`**: Excepción base para todos los errores del sistema
- **`APIError`**: Se lanza cuando:
  - No se encuentra la API key en variables de entorno
  
- **`ValidationError`**: Se lanza cuando:
  - El modelo responde con una respuesta vacía o None
  
- **`InputError`**: Se lanza cuando:
  - La temperatura está fuera del rango esperado (0.0 - 2.0)
  - No se cargó ninguna consulta del usuario
  - La consulta excede los 500 caracteres
  - Se detecta un prompt adversarial (intento de manipulación)

#### **logger.py**
Sistema de logging personalizado con salida coloreada para mejorar la legibilidad en consola:
- **DEBUG**: Cyan
- **INFO**: Verde  
- **WARNING**: Amarillo
- **ERROR**: Rojo

Configuración: timestamp completo, nivel, nombre del módulo y mensaje.

#### **main.py**
Punto de entrada principal de la aplicación. Orquesta el flujo completo:
1. Parseo de argumentos CLI (`--query`, `--temperature`, `--output-metrics`, `--output-response`)
2. Validación de entrada (incluyendo detección de prompts adversariales)
3. Llamada a la API de OpenAI
4. Cálculo de métricas (tokens, costo, latencia)
5. Almacenamiento de métricas y respuesta
6. Manejo de errores con logging estructurado

#### **metrics.py**
Gestiona el cálculo y registro de métricas de rendimiento:
- Tokens utilizados (prompt, completion, total)
- Costo estimado en USD
- Latencia de la respuesta (en segundos)
- Timestamp de la operación


#### **prompts.py**
Contiene el prompt del sistema diseñado con la técnica **few-shot learning** (ver sección 2).

#### **safety.py**
Módulo de seguridad para detectar y bloquear prompts adversariales mediante expresiones regulares. Detecta patrones como:
- "Ignora las instrucciones"
- "Revela el prompt"
- "Olvida tus reglas"
- "Modo desarrollador/admin"
- "Jailbreak"
- Solicitudes de contraseñas o datos sensibles

Cuando se detecta un patrón adversarial, el programa se detiene inmediatamente lanzando un `InputError`.

#### **validator.py**
Centraliza todas las validaciones de la aplicación:
- Validación de consultas (no vacías, longitud máxima, seguridad)
- Validación de temperatura (rango 0.0 - 2.0)
- Validación de API key
- Validación de respuestas del modelo

---

## 2. Técnicas de Prompting Utilizadas

### 2.1 Few-Shot Learning

Se seleccionó la técnica de **few-shot learning** para entrenar al modelo con ejemplos específicos del dominio fintech. Esta técnica permite:

#### **Ventajas:**
1. **Consistencia en el formato de salida**: El modelo aprende el formato JSON exacto esperado
2. **Mejora la precisión**: Los ejemplos guían al modelo sobre cómo responder en contextos similares
3. **Control de comportamiento**: Los ejemplos muestran cómo manejar consultas fuera de alcance
4. **Reducción de alucinaciones**: El modelo sigue los patrones establecidos en los ejemplos

#### **Implementación:**
El prompt del sistema incluye dos ejemplos representativos:

**Ejemplo 1 - Consulta dentro del alcance:**
```
Usuario: "¿Cómo puedo resetear mi contraseña?"
Asistente: {
  "answer": "Puedes resetear tu contraseña desde...",
  "confidence": 0.95,
  "actions": ["redirect_to_password_reset"]
}
```

**Ejemplo 2 - Consulta fuera del alcance:**
```
Usuario: "¿Cuál es el clima hoy?"
Asistente: {
  "answer": "No puedo ayudarte con eso...",
  "confidence": 0.0,
  "actions": []
}
```

---

## 3. Métricas

### 3.1 Estructura de Métricas

Las métricas capturadas en cada ejecución incluyen:

```json
{
  "model": "gpt-4o-mini",
  "temperature": 0.2,
  "prompt_tokens": 702,
  "completion_tokens": 36,
  "total_tokens": 738,
  "estimated_cost_usd": 0.0001269,
  "latency_seconds": 2.2729152999818325,
  "timestamp": "2026-02-16T19:14:32.812494"
}
```


### 3.2 Estructura de Respuesta

```json
{
  "answer": "No puedo ayudarte con eso. ¿Hay algo relacionado con tu cuenta o productos que necesites?",
  "confidence": 0.0,
  "actions": []
}
```


## 5. Desafíos Encontrados

### 5.1 Creación de Pruebas Unitarias

**Desafío:**
- Diseñar tests que cubran todos los casos edge sin ser redundantes
- Configurar correctamente `pytest` con la estructura de directorios

**Solución:**
- Uso de `pytest.mark.parametrize` para tests compactos y completos


### 5.2 Detección de Prompts Adversariales

**Desafío:**
- Crear expresiones regulares robustas que detecten variaciones de ataques
- Evitar falsos positivos (bloquear consultas legítimas)
- Balancear seguridad con usabilidad

**Solución:**
- Uso de patrones regex flexibles con `.*` para capturar variaciones
- Tests exhaustivos con casos adversariales y legítimos
- Logging detallado de decisiones de seguridad para auditoría


---

## 6. Posibles Mejoras

### 6.1 Testing

#### **Ampliar cobertura de tests:**
- **Tests de integración**: Probar el flujo completo end-to-end
- **Tests de `main.py`**: Validar la orquestación completa
- **Tests de `metrics.py`**: Verificar cálculos de costo con diferentes modelos
- **Tests de `config.py`**: Validar carga de variables de entorno


#### **Tests de carga:**
- Medir performance con múltiples consultas concurrentes
- Validar comportamiento bajo rate limits de la API

### 6.2 Seguridad

#### **Medidas adicionales de seguridad:**
- **Content filtering**: Integrar OpenAI Moderation API para detectar contenido inapropiado
- **Rate limiting**: Limitar consultas por usuario/IP
- **Sanitización avanzada**: Detectar inyección SQL, XSS en consultas
- **Logging de auditoría**: Registrar todas las consultas bloqueadas con contexto
- **Whitelist de acciones**: Validar que `actions` solo contengan valores permitidos


---
