# 🚀 Instrucciones Rápidas - Análisis No Paramétrico

## ✅ **Aplicación Lista para Usar**

La aplicación está ejecutándose en: **http://localhost:5000**

---

## 📋 **Pasos para Usar:**

### 1. **Abrir la Aplicación**
- Ve a tu navegador web
- Ingresa: `http://localhost:5000`
- ¡Listo! Ya puedes usar la aplicación

### 2. **Elegir la Prueba**
- Haz clic en la pestaña de la prueba que necesites:
  - **Wilcoxon** - Para datos pareados
  - **Mann-Whitney** - Para dos grupos independientes
  - **Kruskal-Wallis** - Para múltiples grupos
  - **Friedman** - Para medidas repetidas
  - **Chi-Cuadrado** - Para tablas de contingencia
  - **Kolmogorov-Smirnov** - Para comparar distribuciones

### 3. **Ingresar Datos**
- **Para listas:** Separa los valores con comas o espacios
  ```
  Ejemplo: 1, 2, 3, 4, 5
  ```
- **Para matrices (Chi-Cuadrado):** Una fila por línea
  ```
  Ejemplo:
  10, 20
  15, 25
  ```

### 4. **Ejecutar la Prueba**
- Haz clic en el botón "Ejecutar Prueba"
- Espera unos segundos para el procesamiento
- ¡Listo! Verás los resultados y gráficos

---

## 🎯 **Ejemplos Rápidos:**

### **Prueba de Wilcoxon:**
```
Muestra 1: 65, 70, 75, 80, 85
Muestra 2: 70, 75, 80, 85, 90
```

### **Chi-Cuadrado:**
```
10, 20
15, 25
```

---

## 📊 **Interpretar Resultados:**

- **p < 0.05** = Significativo (Rechazar H0)
- **p ≥ 0.05** = No significativo (No rechazar H0)

---

## 🔧 **Si hay Problemas:**

1. **Verifica que la aplicación esté ejecutándose**
2. **Asegúrate de que los datos sean numéricos**
3. **Revisa que las muestras tengan el tamaño correcto**
4. **Para Friedman: todas las muestras deben tener la misma longitud**

---

## 📱 **Características:**

- ✅ **Responsive** - Funciona en móviles y tablets
- ✅ **Gráficos automáticos** - Visualización de resultados
- ✅ **Interpretación automática** - Explicación de resultados
- ✅ **Manejo de errores** - Mensajes informativos

---

**¡Disfruta analizando tus datos estadísticos! 📈** 