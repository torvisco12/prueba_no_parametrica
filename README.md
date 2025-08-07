# Realizado por TyCodEv 
Este es un proyecto de código abierto y licencia libre. Siéntete libre de usarlo, modificarlo y distribuirlo.# Análisis de Pruebas No Paramétricas

**Autor:** TyCodEv

Este es un proyecto de código abierto y licencia libre. Siéntete libre de usarlo, modificarlo y distribuirlo.
# Análisis de Pruebas No Paramétricas

Esta aplicación web proporciona una interfaz moderna y fácil de usar para realizar análisis estadísticos no paramétricos. La aplicación incluye las pruebas más comunes utilizadas en estadística inferencial.

## Características

### Pruebas No Paramétricas Incluidas:

1. **Prueba de Wilcoxon** - Para datos pareados
2. **Prueba de Mann-Whitney U** - Para comparación de dos grupos independientes
3. **Prueba de Kruskal-Wallis** - Para comparación de múltiples grupos independientes
4. **Prueba de Friedman** - Para datos de medidas repetidas
5. **Prueba de Chi-Cuadrado** - Para tablas de contingencia
6. **Prueba de Kolmogorov-Smirnov** - Para comparación de distribuciones

### Funcionalidades:

- ✅ Interfaz web moderna y responsiva
- ✅ Visualización gráfica de resultados
- ✅ Interpretación automática de valores p
- ✅ Manejo de errores robusto
- ✅ Diseño adaptativo para móviles y tablets
- ✅ Gráficos interactivos y explicativos

## Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   # Si tienes git instalado
   git clone <url-del-repositorio>
   cd no_parametrica
   ```

2. **Crear un entorno virtual (recomendado)**
   ```bash
   # En Windows
   python -m venv venv
   venv\Scripts\activate

   # En macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

## Uso

### Ejecutar la Aplicación

1. **Iniciar el servidor**
   ```bash
   python app.py
   ```

2. **Abrir en el navegador**
   ```
   http://localhost:5000
   ```

### Cómo Usar la Aplicación

#### 1. Prueba de Wilcoxon
- **Uso**: Comparar dos muestras relacionadas (datos pareados)
- **Entrada**: Dos listas de valores numéricos
- **Ejemplo**: Antes y después de un tratamiento

#### 2. Prueba de Mann-Whitney U
- **Uso**: Comparar dos grupos independientes
- **Entrada**: Dos listas de valores numéricos
- **Ejemplo**: Comparar rendimiento entre dos grupos de estudiantes

#### 3. Prueba de Kruskal-Wallis
- **Uso**: Comparar múltiples grupos independientes
- **Entrada**: Tres listas de valores numéricos
- **Ejemplo**: Comparar rendimiento entre tres métodos de enseñanza

#### 4. Prueba de Friedman
- **Uso**: Comparar múltiples tratamientos en los mismos sujetos
- **Entrada**: Tres listas de valores numéricos (misma longitud)
- **Ejemplo**: Evaluar tres tratamientos en los mismos pacientes

#### 5. Prueba de Chi-Cuadrado
- **Uso**: Analizar tablas de contingencia
- **Entrada**: Matriz de valores (2x2 o mayor)
- **Ejemplo**: Analizar relación entre variables categóricas

#### 6. Prueba de Kolmogorov-Smirnov
- **Uso**: Comparar distribuciones de dos muestras
- **Entrada**: Dos listas de valores numéricos
- **Ejemplo**: Verificar si dos muestras provienen de la misma distribución

### Formato de Datos

#### Para listas de valores:
```
1, 2, 3, 4, 5
```
o
```
1 2 3 4 5
```

#### Para matrices (Chi-Cuadrado):
```
10, 20
15, 25
```

## Interpretación de Resultados

### Valor p (p-value):
- **p < 0.001**: Altamente significativo
- **p < 0.01**: Muy significativo  
- **p < 0.05**: Significativo
- **p < 0.1**: Marginalmente significativo
- **p ≥ 0.1**: No significativo

### Decisión:
- **Rechazar H0**: Cuando p < 0.05 (significativo)
- **No rechazar H0**: Cuando p ≥ 0.05 (no significativo)

## Estructura del Proyecto

```
no_parametrica/
├── app.py                 # Aplicación principal Flask
├── requirements.txt       # Dependencias de Python
├── README.md             # Este archivo
└── templates/
    └── index.html        # Interfaz web
```

## Tecnologías Utilizadas

### Backend:
- **Flask**: Framework web de Python
- **SciPy**: Biblioteca para estadística
- **NumPy**: Computación numérica
- **Matplotlib**: Generación de gráficos
- **Seaborn**: Visualización estadística

### Frontend:
- **Bootstrap 5**: Framework CSS
- **Font Awesome**: Iconos
- **JavaScript**: Interactividad
- **HTML5/CSS3**: Estructura y diseño

## Características Técnicas

- **API RESTful**: Endpoints para cada prueba estadística
- **Gráficos dinámicos**: Generación automática de visualizaciones
- **Responsive Design**: Adaptable a diferentes dispositivos
- **Manejo de errores**: Validación de datos y mensajes informativos
- **Código limpio**: Estructura modular y bien documentada

## Contribuciones

Para contribuir al proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crea un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Soporte

Si encuentras algún problema o tienes preguntas:

1. Revisa la documentación
2. Verifica que todas las dependencias estén instaladas correctamente
3. Asegúrate de que los datos estén en el formato correcto
4. Abre un issue en el repositorio

## Ejemplos de Uso

### Ejemplo 1: Prueba de Wilcoxon
**Datos de entrada:**
- Muestra 1: `1, 2, 3, 4, 5`
- Muestra 2: `2, 3, 4, 5, 6`

**Interpretación:** Compara si hay diferencias significativas entre las dos mediciones.

### Ejemplo 2: Chi-Cuadrado
**Matriz de entrada:**
```
10, 20
15, 25
```

**Interpretación:** Analiza si hay asociación entre las variables categóricas.

---

**Desarrollado para el curso de Estadística Inferencial - UNAMBA** 