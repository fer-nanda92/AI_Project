# AI_Project - Sistema de recomendación de productos

## 1. Información del proyecto

- Institución: INACAP.
- Unidad: 3.
- Semana: 8.
- Actividad: Actividad formativa GitHub Copilot.
- Modalidad: Individual.

## 2. Introducción

El presente proyecto consiste en el desarrollo de un sistema de recomendación de productos mediante inteligencia artificial y aprendizaje automático, utilizando GitHub Copilot como herramienta de asistencia en la programación.

El sistema analiza las preferencias de un usuario para recomendar una categoría de productos mediante el algoritmo K-Nearest Neighbors (KNN).

## 3. Objetivo

Explorar las tendencias emergentes de inteligencia artificial mediante el uso práctico de GitHub Copilot, desarrollando una solución de aprendizaje automático capaz de generar recomendaciones a partir de las características de los usuarios.

## 4. Tecnologías utilizadas

- Python.
- Visual Studio Code.
- GitHub.
- GitHub Copilot.
- NumPy.
- Pandas.
- Scikit-learn.
- Git.

## 5. Proceso de desarrollo

### 5.1. Configuración de GitHub Copilot

Se verificó que GitHub Copilot estuviera integrado y habilitado en Visual Studio Code para utilizar sus capacidades de asistencia en la generación de código.

![GitHub Copilot instalado](evidencias/01_copilot_instalado.png)

### 5.2. Creación del repositorio

Se creó un repositorio denominado AI_Project en GitHub, incorporando un archivo README, un archivo .gitignore para Python y una licencia MIT.

![Repositorio creado](evidencias/02_repositorio_creado.png)

### 5.3. Clonación del repositorio

Se clonó el repositorio en el equipo local y se abrió mediante Visual Studio Code para desarrollar el proyecto.

![Repositorio clonado](evidencias/03_repositorio_clonado.png)

### 5.4. Generación del código mediante GitHub Copilot

Se creó el archivo recommendation_system.py y se utilizaron instrucciones en lenguaje natural para solicitar a GitHub Copilot la generación de un sistema de recomendación basado en el algoritmo KNN.

Se solicitó incorporar datos sintéticos, normalización de características, entrenamiento, evaluación y ejemplos de predicción.

![Generación del código](evidencias/04_generacion_codigo_copilot.png)

### 5.5. Instalación de dependencias

Se instalaron las bibliotecas necesarias mediante el siguiente comando:

```bash
python -m pip install numpy pandas scikit-learn
```

### 5.6. Ejecución y pruebas

Se ejecutó el programa desde la terminal de Visual Studio Code:

```bash
python recommendation_system.py
```

El sistema se ejecutó correctamente, generando 300 registros sintéticos y obteniendo una exactitud del 93,33%.

![Prueba de funcionamiento](evidencias/05_prueba_funcionamiento.png)

## 6. Funcionamiento del sistema

El sistema utiliza tres características principales:

- Presupuesto disponible.
- Nivel de interés en tecnología.
- Nivel de interés en deportes.

Estas características se utilizan para entrenar un modelo de aprendizaje supervisado mediante KNN.

El algoritmo identifica ejemplos similares para predecir una categoría de productos adecuada a las preferencias ingresadas.

## 7. Resultados obtenidos

| Indicador | Resultado |
|---|---|
| Registros sintéticos | 300 |
| Algoritmo | KNN |
| Exactitud del modelo | 93,33% |
| Ejecución | Exitosa |

### Ejemplos de recomendación

| Presupuesto | Tecnología | Deportes | Recomendación |
|---|---|---|---|
| $900.000 | 9/10 | 2/10 | Tecnología |
| $350.000 | 2/10 | 9/10 | Deportes |

## 8. Fortalezas y limitaciones

GitHub Copilot permitió agilizar la generación de código y facilitar la implementación de un algoritmo de aprendizaje automático.

Sin embargo, el código generado mediante inteligencia artificial requiere supervisión humana, revisión y pruebas de funcionamiento.

Además, los datos utilizados son sintéticos, por lo que la exactitud obtenida no garantiza el mismo rendimiento en situaciones comerciales reales.

## 9. Instrucciones de ejecución

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

Ejecutar el programa:

```bash
python recommendation_system.py
```

## 10. Conclusión

El desarrollo de esta actividad permitió aplicar herramientas emergentes de inteligencia artificial al ámbito de la programación.

Mediante GitHub Copilot fue posible generar un sistema de recomendación funcional utilizando Python y aprendizaje automático.

Los resultados obtenidos demuestran el potencial de estas herramientas para optimizar el desarrollo de software, destacando la importancia de la supervisión humana y la validación de los resultados generados.

## 11. Referencias

- GitHub. (s. f.). GitHub Copilot Documentation. https://docs.github.com/en/copilot
- Scikit-learn. (s. f.). Nearest Neighbors. https://scikit-learn.org/stable/modules/neighbors.html
