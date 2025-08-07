# Ejemplos de Uso - Pruebas No Paramétricas

## 🎯 Ejemplos Prácticos para cada Prueba

### 1. **Prueba de Wilcoxon** - Datos Pareados

**Situación:** Comparar el rendimiento de estudiantes antes y después de un curso de matemáticas.

**Datos de entrada:**
```
Muestra 1 (Antes): 65, 70, 75, 80, 85, 90, 95, 100, 105, 110
Muestra 2 (Después): 70, 75, 80, 85, 90, 95, 100, 105, 110, 115
```

**Interpretación esperada:** Si p < 0.05, hay evidencia de que el curso mejoró significativamente el rendimiento.

---

### 2. **Prueba de Mann-Whitney U** - Dos Grupos Independientes

**Situación:** Comparar el tiempo de respuesta entre dos grupos de edad.

**Datos de entrada:**
```
Grupo 1 (Jóvenes): 2.1, 2.3, 2.5, 2.7, 2.9, 3.1, 3.3, 3.5
Grupo 2 (Adultos): 2.8, 3.0, 3.2, 3.4, 3.6, 3.8, 4.0, 4.2
```

**Interpretación esperada:** Si p < 0.05, hay diferencias significativas en el tiempo de respuesta entre grupos.

---

### 3. **Prueba de Kruskal-Wallis** - Múltiples Grupos

**Situación:** Comparar la satisfacción laboral entre tres departamentos.

**Datos de entrada:**
```
Grupo 1 (Ventas): 6, 7, 8, 9, 10, 11, 12, 13
Grupo 2 (Marketing): 5, 6, 7, 8, 9, 10, 11, 12
Grupo 3 (IT): 4, 5, 6, 7, 8, 9, 10, 11
```

**Interpretación esperada:** Si p < 0.05, al menos un departamento tiene satisfacción significativamente diferente.

---

### 4. **Prueba de Friedman** - Medidas Repetidas

**Situación:** Evaluar tres tratamientos médicos en los mismos pacientes.

**Datos de entrada:**
```
Grupo 1 (Tratamiento A): 10, 12, 14, 16, 18, 20
Grupo 2 (Tratamiento B): 11, 13, 15, 17, 19, 21
Grupo 3 (Tratamiento C): 9, 11, 13, 15, 17, 19
```

**Interpretación esperada:** Si p < 0.05, hay diferencias significativas entre los tratamientos.

---

### 5. **Prueba de Chi-Cuadrado** - Tabla de Contingencia

**Situación:** Analizar la relación entre género y preferencia de carrera.

**Matriz de entrada:**
```
20, 30
15, 35
```

**Interpretación:** Si p < 0.05, hay asociación significativa entre género y preferencia de carrera.

---

### 6. **Prueba de Kolmogorov-Smirnov** - Comparación de Distribuciones

**Situación:** Verificar si dos muestras provienen de la misma distribución.

**Datos de entrada:**
```
Muestra 1: 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6
Muestra 2: 1.5, 1.7, 1.9, 2.1, 2.3, 2.5, 2.7, 2.9
```

**Interpretación esperada:** Si p < 0.05, las muestras provienen de distribuciones diferentes.

---

## 📊 Guía de Interpretación

### **Valores p y Significancia:**

| Valor p | Interpretación | Decisión |
|---------|---------------|----------|
| p < 0.001 | Altamente significativo | Rechazar H0 |
| p < 0.01 | Muy significativo | Rechazar H0 |
| p < 0.05 | Significativo | Rechazar H0 |
| p < 0.1 | Marginalmente significativo | Considerar rechazar H0 |
| p ≥ 0.1 | No significativo | No rechazar H0 |

### **Hipótesis Nula (H0):**
- **Wilcoxon:** No hay diferencias entre las muestras pareadas
- **Mann-Whitney:** No hay diferencias entre los dos grupos
- **Kruskal-Wallis:** No hay diferencias entre los grupos
- **Friedman:** No hay diferencias entre los tratamientos
- **Chi-Cuadrado:** No hay asociación entre las variables
- **Kolmogorov-Smirnov:** Las muestras provienen de la misma distribución

---

## 🔧 Consejos de Uso

### **Para datos válidos:**
1. **Asegúrate de que los datos sean numéricos**
2. **Elimina valores faltantes o inválidos**
3. **Verifica que las muestras tengan el tamaño adecuado**

### **Para interpretar resultados:**
1. **Revisa el valor p primero**
2. **Observa el estadístico de prueba**
3. **Examina los gráficos generados**
4. **Considera el contexto del problema**

### **Para reportar resultados:**
1. **Menciona la prueba utilizada**
2. **Reporta el estadístico de prueba**
3. **Incluye el valor p**
4. **Proporciona la interpretación**

---

## 🎓 Casos de Estudio Académicos

### **Estudio 1: Efectividad de Métodos de Enseñanza**
- **Prueba:** Kruskal-Wallis
- **Variables:** Método A vs B vs C
- **Medida:** Calificaciones finales

### **Estudio 2: Impacto de Campaña Publicitaria**
- **Prueba:** Wilcoxon
- **Variables:** Ventas antes vs después
- **Medida:** Número de ventas

### **Estudio 3: Preferencias de Consumo**
- **Prueba:** Chi-Cuadrado
- **Variables:** Edad vs Tipo de producto
- **Medida:** Frecuencias observadas

---

**Nota:** Estos ejemplos son educativos. En aplicaciones reales, asegúrate de que los datos cumplan con los supuestos de cada prueba. 