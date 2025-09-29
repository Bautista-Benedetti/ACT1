# Proyecto: Analisis de Proyectos Estudiantiles

Es parte del equipo de organización de una feria de ciencias escolar donde varios equipos de estudiantes presentan proyectos. Ha recibidodatos estructurados de varias rondas de evaluación y necesitas procesarlos para generar un ranking de equipos.
El codigo fuente con las funciones necesarias se encuentra en el directorio `src`, mientras que los notebooks de analisis estan en la carpeta `notebooks`.

## Instalacion de Dependencias

Para ejecutar este proyecto, se recomienda crear un entorno virtual y luego instalar las dependencias necesarias.

### 1. Crear un entorno virtual (opcional pero recomendado)
```bash
python -m venv venv
```

### 2. Activar el entorno virtual
- En Windows:
  ```bash
  venv\Scripts\activate
  ```
- En macOS/Linux:
  ```bash
  source venv/bin/activate
  ```

### 3. Instalar dependencias
Ejecuta el siguiente comando en la terminal dentro del proyecto:
```bash
pip install -r requirements.txt
```
Si el archivo `requirements.txt` no está presente, puedes generarlo con:
```bash
pip freeze > requirements.txt
```

## Ejecución del Proyecto

Para analizar los datos, ejecuta el script principal:
```bash
python ACT1.py
```

Si deseas trabajar desde un **notebook**, asegurate de estar en el entorno virtual y luego abre Jupyter Notebook:
```bash
jupyter notebook
```
Dentro de Jupyter, navega hasta la carpeta `notebooks` y abre el archivo correspondiente.

## Estructura del Proyecto
```
proyecto/
│── notebooks/           # Notebooks con analisis y resultados
│   ├── ACT1.ipynb       # Script del jupyter notebook
│── src/                 # Código fuente y funciones
│   ├── __init__.py      # Este archivo lo hace un paquete
│   ├── funciones.py     # Modulo con funciones principales
│── main.py              # Script principal del ejercicio
│── README.md            # Instrucciones y documentación
│── requirements.txt     # Dependencias del proyecto
```

## Autor
Bautista Benedetti  legajo 17846/7

