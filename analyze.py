"""
Script para analizar y visualizar logs de ejecuciones de modelos LLM
"""
import json
import os
import glob
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime

def load_logs(log_dir="logs"):
    """
    Carga todos los logs JSON del directorio especificado
    
    Args:
        log_dir: Directorio donde están los logs
    
    Returns:
        Lista de diccionarios con los datos de cada log
    """
    log_files = glob.glob(f"{log_dir}/log_*.json")
    logs = []
    
    for file in log_files:
        with open(file, 'r', encoding='utf-8') as f:
            log_data = json.load(f)
            logs.append(log_data)
    
    return logs

def create_comparison_charts(logs):
    """
    Crea gráficas comparativas de los logs
    
    Args:
        logs: Lista de diccionarios con los datos de los logs
    """
    if not logs:
        print("No hay logs para analizar")
        return
    
    # Convertir a DataFrame para facilitar análisis
    df = pd.DataFrame(logs)
    
    # Crear figura con subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('Análisis Comparativo de Modelos LLM', fontsize=16, fontweight='bold')
    
    # 1. Tiempo de respuesta por modelo
    ax1 = axes[0, 0]
    if 'model' in df.columns and 'response_time_seconds' in df.columns:
        df.groupby('model')['response_time_seconds'].mean().plot(
            kind='bar', ax=ax1, color=['#3498db', '#e74c3c']
        )
        ax1.set_title('Tiempo Promedio de Respuesta por Modelo')
        ax1.set_ylabel('Segundos')
        ax1.set_xlabel('Modelo')
        ax1.grid(axis='y', alpha=0.3)
        ax1.tick_params(axis='x', rotation=45)
    
    # 2. Tokens totales por modelo
    ax2 = axes[0, 1]
    if 'model' in df.columns and 'total_tokens' in df.columns:
        df.groupby('model')['total_tokens'].mean().plot(
            kind='bar', ax=ax2, color=['#2ecc71', '#f39c12']
        )
        ax2.set_title('Tokens Promedio por Modelo')
        ax2.set_ylabel('Tokens')
        ax2.set_xlabel('Modelo')
        ax2.grid(axis='y', alpha=0.3)
        ax2.tick_params(axis='x', rotation=45)
    
    # 3. Costo por modelo
    ax3 = axes[1, 0]
    if 'model' in df.columns and 'cost_usd' in df.columns:
        df.groupby('model')['cost_usd'].sum().plot(
            kind='bar', ax=ax3, color=['#9b59b6', '#1abc9c']
        )
        ax3.set_title('Costo Total por Modelo (USD)')
        ax3.set_ylabel('USD')
        ax3.set_xlabel('Modelo')
        ax3.grid(axis='y', alpha=0.3)
        ax3.tick_params(axis='x', rotation=45)
    
    # 4. Distribución input vs output tokens
    ax4 = axes[1, 1]
    if 'input_tokens' in df.columns and 'output_tokens' in df.columns:
        models = df['model'].unique()
        x = range(len(models))
        width = 0.35
        
        input_means = [df[df['model'] == m]['input_tokens'].mean() for m in models]
        output_means = [df[df['model'] == m]['output_tokens'].mean() for m in models]
        
        ax4.bar([i - width/2 for i in x], input_means, width, label='Input Tokens', color='#34495e')
        ax4.bar([i + width/2 for i in x], output_means, width, label='Output Tokens', color='#e67e22')
        
        ax4.set_title('Distribución de Tokens: Input vs Output')
        ax4.set_ylabel('Tokens')
        ax4.set_xlabel('Modelo')
        ax4.set_xticks(x)
        ax4.set_xticklabels(models, rotation=45)
        ax4.legend()
        ax4.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    
    # Guardar gráfica
    output_file = 'logs/analysis_report.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"\n✓ Gráficas guardadas en: {output_file}")
    
    plt.show()

def print_summary_stats(logs):
    """
    Imprime estadísticas resumidas de los logs
    
    Args:
        logs: Lista de diccionarios con los datos de los logs
    """
    if not logs:
        print("No hay logs para analizar")
        return
    
    df = pd.DataFrame(logs)
    
    print("\n" + "=" * 70)
    print("RESUMEN ESTADÍSTICO")
    print("=" * 70)
    
    print(f"\nTotal de ejecuciones: {len(df)}")
    print(f"Modelos analizados: {df['model'].nunique()}")
    
    print("\n--- Por Modelo ---")
    for model in df['model'].unique():
        model_df = df[df['model'] == model]
        print(f"\n{model}:")
        print(f"  • Ejecuciones: {len(model_df)}")
        print(f"  • Tiempo promedio: {model_df['response_time_seconds'].mean():.3f}s")
        print(f"  • Tokens promedio: {model_df['total_tokens'].mean():.0f}")
        print(f"  • Costo total: ${model_df['cost_usd'].sum():.6f}")
        print(f"  • Costo promedio: ${model_df['cost_usd'].mean():.6f}")

def run_prompt_comparison():
    """
    Ejecuta una comparación usando los prompts de prompts.json
    """
    # Cargar prompts
    with open('prompts.json', 'r', encoding='utf-8') as f:
        prompts_data = json.load(f)
    
    from ask import ask, save_log
    
    print("\n" + "=" * 70)
    print("EJECUTANDO COMPARACIÓN CON PROMPTS PREDEFINIDOS")
    print("=" * 70)
    
    for prompt_info in prompts_data['prompts']:
        prompt = prompt_info['prompt']
        question = prompt_info['question']
        
        print(f"\n{'-' * 70}")
        print(f"Pregunta: {question}")
        print(f"{'-' * 70}")
        
        # Ejecutar con los tres modelos
        for model in ["gpt-5.2", "gemini-3-flash-preview", "claude-sonnet-4-5"]:
            try:
                print(f"\n[{model}]")
                result = ask(prompt, model=model)
                save_log(result)
                print(f"  Tokens: {result['total_tokens']}")
                print(f"  Tiempo: {result['response_time_seconds']}s")
                print(f"  Costo: ${result['cost_usd']:.6f}")
            except Exception as e:
                print(f"  Error: {str(e)}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "run":
        # Ejecutar comparación con prompts
        run_prompt_comparison()
    
    # Cargar y analizar logs existentes
    print("\n" + "=" * 70)
    print("ANALIZANDO LOGS EXISTENTES")
    print("=" * 70)
    
    logs = load_logs()
    
    if logs:
        print_summary_stats(logs)
        create_comparison_charts(logs)
    else:
        print("\nNo se encontraron logs. Ejecuta primero ask.py o usa 'python analyze.py run'")
