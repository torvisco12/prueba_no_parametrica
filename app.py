from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import numpy as np
import pandas as pd
from scipy import stats
import json
import io
import base64
import matplotlib
matplotlib.use('Agg')  # Usar backend no interactivo
import matplotlib.pyplot as plt
try:
    import seaborn as sns
    SEABORN_AVAILABLE = True
except ImportError:
    SEABORN_AVAILABLE = False
    print("Advertencia: seaborn no está disponible. Los gráficos usarán el estilo por defecto de matplotlib.")

from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)
CORS(app)  # Habilitar CORS para todas las rutas

# Configuración para gráficos
if SEABORN_AVAILABLE:
    plt.style.use('seaborn-v0_8')
    sns.set_palette("husl")
else:
    plt.style.use('default')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/wilcoxon', methods=['POST'])
def wilcoxon_test():
    try:
        data = request.get_json()
        sample1 = np.array(data['sample1'])
        sample2 = np.array(data['sample2'])
        alpha = float(data.get('alpha', 0.05))  # Valor por defecto 0.05 si no se envía
        
        # Realizar prueba de Wilcoxon
        statistic, p_value = stats.wilcoxon(sample1, sample2)
        
        # Crear gráfico
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Boxplot
        ax1.boxplot([sample1, sample2], labels=['Muestra 1', 'Muestra 2'])
        ax1.set_title('Comparación de Distribuciones')
        ax1.set_ylabel('Valores')
        
        # Gráfico de diferencias
        differences = sample1 - sample2
        ax2.hist(differences, bins=15, alpha=0.7, edgecolor='black')
        ax2.axvline(0, color='red', linestyle='--', label='Diferencia = 0')
        ax2.set_title('Distribución de Diferencias')
        ax2.set_xlabel('Diferencia (Muestra 1 - Muestra 2)')
        ax2.set_ylabel('Frecuencia')
        ax2.legend()
        
        plt.tight_layout()
        
        # Convertir gráfico a base64
        img = io.BytesIO()
        plt.savefig(img, format='png', dpi=300, bbox_inches='tight')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()
        plt.close()
        
        # Interpretación con alpha
        if p_value < alpha:
            interpretation = f"Rechazar H₀ (p = {p_value:.4f} < α = {alpha}) → Hay diferencia significativa."
        else:
            interpretation = f"No se rechaza H₀ (p = {p_value:.4f} ≥ α = {alpha}) → No hay evidencia de diferencia significativa."

        return jsonify({
            'statistic': float(statistic),
            'p_value': float(p_value),
            'alpha': alpha,
            'interpretation': interpretation,
            'plot': plot_url
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/mann_whitney', methods=['POST'])
def mann_whitney_test():
    try:
        data = request.get_json()
        sample1 = np.array(data['sample1'])
        sample2 = np.array(data['sample2'])
        alpha = float(data.get('alpha', 0.05))  # Alfa enviado desde interfaz o 0.05 por defecto

        # Prueba de Mann-Whitney U
        statistic, p_value = stats.mannwhitneyu(sample1, sample2, alternative='two-sided')

        # Crear gráfico
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

        # Boxplot
        ax1.boxplot([sample1, sample2], labels=['Grupo 1', 'Grupo 2'])
        ax1.set_title('Comparación de Grupos')
        ax1.set_ylabel('Valores')

        # Histograma
        ax2.hist(sample1, alpha=0.7, label='Grupo 1', bins=15)
        ax2.hist(sample2, alpha=0.7, label='Grupo 2', bins=15)
        ax2.set_title('Distribución de Valores')
        ax2.set_xlabel('Valores')
        ax2.set_ylabel('Frecuencia')
        ax2.legend()

        plt.tight_layout()

        # Imagen base64
        img = io.BytesIO()
        plt.savefig(img, format='png', dpi=300, bbox_inches='tight')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()
        plt.close()

        return jsonify({
            'statistic': float(statistic),
            'p_value': float(p_value),
            'alpha': alpha,
            'interpretation': interpret_p_value(p_value, alpha),
            'plot': plot_url
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/kruskal_wallis', methods=['POST'])
def kruskal_wallis_test():
    try:
        data = request.get_json()
        groups = [np.array(group) for group in data['groups']]
        alpha = float(data.get('alpha', 0.05))  # Valor por defecto 0.05 si no se envía
        
        # Realizar prueba de Kruskal-Wallis
        statistic, p_value = stats.kruskal(*groups)
        
        # Crear gráfico
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
        
        # Boxplot
        ax1.boxplot(groups, labels=[f'Grupo {i+1}' for i in range(len(groups))])
        ax1.set_title('Comparación de Múltiples Grupos')
        ax1.set_ylabel('Valores')
        
        # Gráfico de medias
        means = [np.mean(group) for group in groups]
        ax2.bar(range(len(groups)), means, alpha=0.7)
        ax2.set_title('Medias de los Grupos')
        ax2.set_xlabel('Grupos')
        ax2.set_ylabel('Media')
        ax2.set_xticks(range(len(groups)))
        ax2.set_xticklabels([f'Grupo {i+1}' for i in range(len(groups))])
        
        plt.tight_layout()
        
        # Convertir gráfico a base64
        img = io.BytesIO()
        plt.savefig(img, format='png', dpi=300, bbox_inches='tight')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()
        plt.close()
        
        return jsonify({
            'statistic': float(statistic),
            'p_value': float(p_value),
            'alpha': alpha,
            'interpretation': interpret_p_value(p_value, alpha),
            'plot': plot_url
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/friedman', methods=['POST'])
def friedman_test():
    try:
        data = request.get_json()
        groups = [np.array(group) for group in data['groups']]
        alpha = float(data.get('alpha', 0.05))  # Valor por defecto 0.05 si no se envía
        
        # Validar que todos los grupos tengan la misma longitud
        lengths = [len(group) for group in groups]
        if len(set(lengths)) > 1:
            return jsonify({'error': 'Todos los grupos deben tener la misma cantidad de observaciones'}), 400
        
        # Validar que haya al menos 3 grupos
        if len(groups) < 3:
            return jsonify({'error': 'Se requieren al menos 3 grupos para la prueba de Friedman'}), 400
        
        # Validar que cada grupo tenga al menos 3 observaciones
        if any(len(group) < 3 for group in groups):
            return jsonify({'error': 'Cada grupo debe tener al menos 3 observaciones'}), 400
        
        # Realizar prueba de Friedman
        statistic, p_value = stats.friedmanchisquare(*groups)
        
        # Crear gráfico
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
        
        # Gráfico de líneas
        for i, group in enumerate(groups):
            ax1.plot(range(len(group)), group, marker='o', label=f'Grupo {i+1}')
        ax1.set_title('Evolución de Valores por Grupo')
        ax1.set_xlabel('Observaciones')
        ax1.set_ylabel('Valores')
        ax1.legend()
        
        # Gráfico de medias
        means = [np.mean(group) for group in groups]
        ax2.bar(range(len(groups)), means, alpha=0.7)
        ax2.set_title('Medias de los Grupos')
        ax2.set_xlabel('Grupos')
        ax2.set_ylabel('Media')
        ax2.set_xticks(range(len(groups)))
        ax2.set_xticklabels([f'Grupo {i+1}' for i in range(len(groups))])
        
        plt.tight_layout()
        
        # Convertir gráfico a base64
        img = io.BytesIO()
        plt.savefig(img, format='png', dpi=300, bbox_inches='tight')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()
        plt.close()
        
        return jsonify({
            'statistic': float(statistic),
            'p_value': float(p_value),
            'alpha': alpha,
            'interpretation': interpret_p_value(p_value, alpha),
            'plot': plot_url
        })
    except Exception as e:
        return jsonify({'error': f'Error en la prueba de Friedman: {str(e)}'}), 400

@app.route('/api/chi_square', methods=['POST'])
def chi_square_test():
    try:
        data = request.get_json()
        observed = np.array(data['observed'])
        alpha = float(data.get('alpha', 0.05))  # Valor por defecto 0.05 si no se envía
        
        # Realizar prueba de Chi-cuadrado
        statistic, p_value, dof, expected = stats.chi2_contingency(observed)
        
        # Crear gráfico
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
        
        # Heatmap de valores observados
        im1 = ax1.imshow(observed, cmap='Blues', aspect='auto')
        ax1.set_title('Valores Observados')
        for i in range(observed.shape[0]):
            for j in range(observed.shape[1]):
                ax1.text(j, i, observed[i, j], ha='center', va='center')
        ax1.set_xlabel('Columnas')
        ax1.set_ylabel('Filas')
        plt.colorbar(im1, ax=ax1)
        
        # Heatmap de valores esperados
        im2 = ax2.imshow(expected, cmap='Greens', aspect='auto')
        ax2.set_title('Valores Esperados')
        for i in range(expected.shape[0]):
            for j in range(expected.shape[1]):
                ax2.text(j, i, f'{expected[i, j]:.1f}', ha='center', va='center')
        ax2.set_xlabel('Columnas')
        ax2.set_ylabel('Filas')
        plt.colorbar(im2, ax=ax2)
        
        plt.tight_layout()
        
        # Convertir gráfico a base64
        img = io.BytesIO()
        plt.savefig(img, format='png', dpi=300, bbox_inches='tight')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()
        plt.close()
        
        return jsonify({
            'statistic': float(statistic),
            'p_value': float(p_value),
            'dof': int(dof),
            'alpha': alpha,
            'interpretation': interpret_p_value(p_value, alpha),
            'plot': plot_url
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/kolmogorov_smirnov', methods=['POST'])
def kolmogorov_smirnov_test():
    try:
        data = request.get_json()
        sample1 = np.array(data['sample1'])
        sample2 = np.array(data['sample2'])
        alpha = float(data.get('alpha', 0.05))  # Valor por defecto 0.05 si no se envía
        
        # Realizar prueba de Kolmogorov-Smirnov
        statistic, p_value = stats.ks_2samp(sample1, sample2)
        
        # Crear gráfico
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
        
        # Histograma comparativo
        ax1.hist(sample1, alpha=0.7, label='Muestra 1', bins=20)
        ax1.hist(sample2, alpha=0.7, label='Muestra 2', bins=20)
        ax1.set_title('Distribución de Valores')
        ax1.set_xlabel('Valores')
        ax1.set_ylabel('Frecuencia')
        ax1.legend()
        
        # Función de distribución acumulativa
        sorted_sample1 = np.sort(sample1)
        sorted_sample2 = np.sort(sample2)
        y1 = np.arange(1, len(sorted_sample1) + 1) / len(sorted_sample1)
        y2 = np.arange(1, len(sorted_sample2) + 1) / len(sorted_sample2)
        
        ax2.plot(sorted_sample1, y1, label='Muestra 1', linewidth=2)
        ax2.plot(sorted_sample2, y2, label='Muestra 2', linewidth=2)
        ax2.set_title('Función de Distribución Acumulativa')
        ax2.set_xlabel('Valores')
        ax2.set_ylabel('Probabilidad Acumulativa')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Convertir gráfico a base64
        img = io.BytesIO()
        plt.savefig(img, format='png', dpi=300, bbox_inches='tight')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()
        plt.close()
        
        return jsonify({
            'statistic': float(statistic),
            'p_value': float(p_value),
            'alpha': alpha,
            'interpretation': interpret_p_value(p_value, alpha),
            'plot': plot_url
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

def interpret_p_value(p_value, alpha=0.05):
    """Interpreta el valor p y proporciona una conclusión basada en el nivel de significancia"""
    if p_value < alpha:
        return f"Rechazar H₀ (p = {p_value:.4f} < α = {alpha}) → Hay diferencia significativa."
    else:
        return f"No se rechaza H₀ (p = {p_value:.4f} ≥ α = {alpha}) → No hay evidencia de diferencia significativa."

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000) 