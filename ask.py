from openai import OpenAI
from google import genai
from anthropic import Anthropic
import dotenv
import os
import time
import json
from datetime import datetime

dotenv.load_dotenv()

# Configuración de precios por modelo (USD por 1K tokens)
PRICING = {
    "gpt-5.2": {
        "input": 0.01,   # Precio estimado por 1K tokens de entrada
        "output": 0.03   # Precio estimado por 1K tokens de salida
    },
    "gemini-3-flash-preview": {
        "input": 0.00025,  # Precio por 1K tokens de entrada
        "output": 0.0005   # Precio por 1K tokens de salida
    },
    "claude-sonnet-4-5": {
        "input": 0.003,  # Precio por 1K tokens de entrada
        "output": 0.015  # Precio por 1K tokens de salida
    }
}

def call_openai(prompt, model="gpt-5.2"):
    """Llama a la API de OpenAI y retorna métricas"""
    client = OpenAI()
    start_time = time.time()
    
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )
    
    elapsed_time = time.time() - start_time
    
    # Extraer información de tokens
    input_tokens = response.usage.prompt_tokens
    output_tokens = response.usage.completion_tokens
    total_tokens = response.usage.total_tokens
    
    # Calcular costo
    cost = (input_tokens / 1000 * PRICING[model]["input"]) + \
           (output_tokens / 1000 * PRICING[model]["output"])
    
    return {
        "text": response.choices[0].message.content,
        "total_tokens": total_tokens,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "response_time_seconds": round(elapsed_time, 3),
        "cost_usd": round(cost, 6),
        "model": model
    }

def call_gemini(prompt, model="gemini-3-flash-preview"):
    """Llama a la API de Gemini y retorna métricas"""
    # El cliente obtiene la API key de la variable de entorno GEMINI_API_KEY
    client = genai.Client()
    
    start_time = time.time()
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )
    elapsed_time = time.time() - start_time
    
    # Extraer información de tokens
    input_tokens = response.usage_metadata.prompt_token_count
    output_tokens = response.usage_metadata.candidates_token_count
    total_tokens = response.usage_metadata.total_token_count
    
    # Calcular costo
    cost = (input_tokens / 1000 * PRICING[model]["input"]) + \
           (output_tokens / 1000 * PRICING[model]["output"])
    
    return {
        "text": response.text,
        "total_tokens": total_tokens,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "response_time_seconds": round(elapsed_time, 3),
        "cost_usd": round(cost, 6),
        "model": model
    }

def call_anthropic(prompt, model="claude-sonnet-4-5"):
    """Llama a la API de Anthropic y retorna métricas"""
    client = Anthropic()
    
    start_time = time.time()
    response = client.messages.create(
        model=model,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )
    elapsed_time = time.time() - start_time
    
    # Extraer información de tokens
    input_tokens = response.usage.input_tokens
    output_tokens = response.usage.output_tokens
    total_tokens = input_tokens + output_tokens
    
    # Calcular costo
    cost = (input_tokens / 1000 * PRICING[model]["input"]) + \
           (output_tokens / 1000 * PRICING[model]["output"])
    
    return {
        "text": response.content[0].text,
        "total_tokens": total_tokens,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "response_time_seconds": round(elapsed_time, 3),
        "cost_usd": round(cost, 6),
        "model": model
    }

def ask(prompt, model="gpt-5.2"):
    """
    Función principal para hacer preguntas a diferentes modelos LLM
    
    Args:
        prompt: La pregunta o solicitud
        model: El modelo a usar ("gpt-5.2", "gemini-3-flash-preview" o "claude-sonnet-4-5")
    
    Returns:
        dict con texto, tokens, tiempo y costo en formato JSON
    """
    if model == "gpt-5.2":
        result = call_openai(prompt, model)
    elif model == "gemini-3-flash-preview":
        result = call_gemini(prompt, model)
    elif model == "claude-sonnet-4-5":
        result = call_anthropic(prompt, model)
    else:
        raise ValueError(f"Modelo no soportado: {model}. Use 'gpt-5.2', 'gemini-3-flash-preview' o 'claude-sonnet-4-5'")
    
    # Agregar información adicional
    result["prompt"] = prompt
    result["timestamp"] = datetime.now().isoformat()
    
    return result

def save_log(result, log_dir="logs"):
    """
    Guarda el resultado de la ejecución en un archivo JSON con timestamp
    
    Args:
        result: Diccionario con los resultados de la ejecución
        log_dir: Directorio donde guardar los logs
    """
    os.makedirs(log_dir, exist_ok=True)
    
    # Crear nombre de archivo con timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_name = result["model"].replace("-", "_").replace(".", "_")
    filename = f"{log_dir}/log_{model_name}_{timestamp}.json"
    
    # Guardar el log
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    
    print(f"\n✓ Log guardado en: {filename}")
    return filename

if __name__ == "__main__":
    # Ejemplo de uso
    prompt = "Write a short bedtime story about a Berny."
    
    # Probar con OpenAI
    print("=" * 60)
    print("PROBANDO CON OPENAI GPT-5.2")
    print("=" * 60)
    result_openai = ask(prompt, model="gpt-5.2")
    print(json.dumps(result_openai, indent=2, ensure_ascii=False))
    save_log(result_openai)
    
    print("\n" + "=" * 60)
    print("PROBANDO CON GEMINI 3 FLASH PREVIEW")
    print("=" * 60)
    result_gemini = ask(prompt, model="gemini-3-flash-preview")
    print(json.dumps(result_gemini, indent=2, ensure_ascii=False))
    save_log(result_gemini)
    
    print("\n" + "=" * 60)
    print("PROBANDO CON CLAUDE SONNET 4.5")
    print("=" * 60)
    result_claude = ask(prompt, model="claude-sonnet-4-5")
    print(json.dumps(result_claude, indent=2, ensure_ascii=False))
    save_log(result_claude)