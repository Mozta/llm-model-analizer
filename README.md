# LLM Model Analyzer

Sistema para comparar y analizar diferentes modelos de lenguaje (LLM) mediante interacción directa con sus APIs.

## Descripción

Este proyecto proporciona una base práctica para entender cómo funcionan los modelos de lenguaje mediante:
- Ejecución directa de APIs de diferentes proveedores (OpenAI, Google Gemini, Anthropic Claude)
- Registro detallado de métricas (tokens, tiempo de respuesta, costos)
- Análisis comparativo con visualizaciones
- Prompts educativos predefinidos sobre conceptos clave de IA

## Propósito

Este proyecto está diseñado para enseñar:
1. Cómo interactuar directamente con APIs de LLMs
2. Diferencias entre modelos (velocidad, costo, calidad de respuesta)
3. Métricas importantes (tokens, latencia, pricing)
4. Observabilidad y logging en aplicaciones de IA
5. Fundamentos de desarrollo con modelos de lenguaje

## Estructura del Proyecto

```
ejemplo_base/
├── scripts/
│   ├── base_openai.py       # Ejemplo básico de OpenAI
│   ├── base_gemini.py        # Ejemplo básico de Google Gemini
│   └── base_anthropic.py     # Ejemplo básico de Anthropic Claude
├── logs/                     # Logs de ejecuciones en formato JSON
├── ask.py                    # Sistema principal de consultas y logging
├── analyze.py                # Análisis y visualización de resultados
├── prompts.json              # Prompts predefinidos
├── requirements.txt          # Dependencias del proyecto
└── README.md                 # Este archivo
```

## Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd ejemplo_base
```

### 2. Crear entorno virtual

```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
OPENAI_API_KEY=tu_clave_de_openai
GEMINI_API_KEY=tu_clave_de_gemini
ANTHROPIC_API_KEY=tu_clave_de_anthropic
```

**Obtener API Keys:**
- OpenAI: https://platform.openai.com/api-keys
- Google Gemini: https://aistudio.google.com/app/apikey
- Anthropic: https://console.anthropic.com/

## Uso

### Scripts Básicos

Ejemplos simples de cada proveedor:

```bash
# OpenAI
python scripts/base_openai.py

# Google Gemini
python scripts/base_gemini.py

# Anthropic Claude
python scripts/base_anthropic.py
```

### Sistema de Comparación

#### Ejecutar consultas individuales

```bash
python ask.py
```

Esto ejecutará el prompt de ejemplo con los 3 modelos y guardará logs automáticamente.

#### Comparación con prompts educativos

```bash
python analyze.py run
```

Ejecuta los prompts predefinidos en `prompts.json` con todos los modelos

#### Analizar logs existentes

```bash
python analyze.py
```

Genera:
- Resumen estadístico en consola
- Gráficas comparativas (`logs/analysis_report.png`)


## Métricas Registradas

Cada ejecución guarda:
- **Prompt**: Texto de entrada enviado
- **Response**: Respuesta del modelo
- **Tokens**: Input, output y total
- **Tiempo**: Latencia de respuesta en segundos
- **Costo**: Cálculo automático en USD
- **Timestamp**: Fecha y hora de ejecución
- **Modelo**: Identificador del modelo usado

## Formato de Logs

Los logs se guardan en `logs/` con el formato:

```
log_<modelo>_<timestamp>.json
```

Ejemplo: `log_gpt_5_2_20260203_120000.json`

Contenido del log:
```json
{
  "text": "Respuesta del modelo...",
  "total_tokens": 500,
  "input_tokens": 50,
  "output_tokens": 450,
  "response_time_seconds": 2.5,
  "cost_usd": 0.0145,
  "model": "gpt-5.2",
  "prompt": "¿Qué es la IA?",
  "timestamp": "2026-02-03T12:00:00.000000"
}
```

## Visualizaciones

El script `analyze.py` genera gráficas que comparan:

1. **Tiempo promedio de respuesta** por modelo
2. **Tokens promedio** por modelo
3. **Costo total** por modelo
4. **Distribución input vs output tokens**

## Prompts Educativos

El archivo `prompts.json` contiene prompts diseñados para enseñar conceptos fundamentales:

```json
{
  "prompts": [
    {
      "id": 1,
      "category": "conceptos_basicos",
      "question": "¿Qué es la Inteligencia Artificial?",
      "prompt": "Explica en 3-4 oraciones qué es la IA..."
    }
  ]
}
```

Puedes agregar más prompts siguiendo esta estructura.

## Personalización

### Agregar un nuevo modelo

1. Añade la función de llamada en `ask.py`:
```python
def call_nuevo_modelo(prompt, model="nombre-modelo"):
    # Implementación
    pass
```

2. Actualiza `PRICING` con los costos del modelo

3. Agrega el modelo en la función `ask()`:
```python
elif model == "nombre-modelo":
    result = call_nuevo_modelo(prompt, model)
```

4. Actualiza la lista en `analyze.py`

### Modificar prompts

Edita `prompts.json` para agregar o modificar prompts de comparación.

## Troubleshooting

### Error: API Key no encontrada
```bash
# Verifica que el archivo .env existe y contiene las claves
cat .env
```


## Recursos Adicionales

- [OpenAI API Docs](https://platform.openai.com/docs)
- [Google Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [Anthropic Claude API Docs](https://docs.anthropic.com/)
---

**Nota**: Este proyecto es material educativo diseñado para comprender los fundamentos de interacción con modelos de lenguaje.
