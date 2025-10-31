# Conversor de Unidades

Una aplicación web monolítica que permite convertir entre diferentes unidades de medida de forma rápida, intuitiva y visualmente atractiva. Ideal para uso personal, educativo o como base para proyectos más avanzados.

## ✨ Funcionalidades

- Conversión de **longitud**: milímetros, centímetros, metros, kilómetros, pulgadas, pies, yardas, millas.
- Conversión de **peso/masa**: miligramos, gramos, kilogramos, onzas, libras.
- Conversión de **temperatura**: Celsius, Fahrenheit, Kelvin.
- Conversión de **velocidad**: km/h, m/s, mph (millas por hora), nudos.
- Interfaz de usuario moderna con pestañas por tipo de conversión, iconos y animaciones suaves.
- Diseño responsive: funciona en móviles, tablets y escritorio.
- Arquitectura limpia: backend en FastAPI + frontend con HTML, CSS y JavaScript.

## 🛠️ Tecnologías utilizadas

### Backend
- **Python 3.13**
- **FastAPI** – Framework moderno y rápido para APIs.
- **Jinja2** – Motor de plantillas para renderizar HTML en el servidor.

### Frontend
- **HTML5** – Estructura semántica.
- **CSS3** – Diseño moderno con sombras, bordes redondeados y transiciones fluidas.
- **JavaScript (Vanilla)** – Interactividad sin dependencias externas.
- **Fetch API** – Comunicación asíncrona con el backend.

## 🚀 Instalación y ejecución

Este proyecto usa [`uv`](https://docs.astral.sh/uv/), el gestor de paquetes y entornos virtuales ultrarrápido para Python.

1. **Clona el repositorio**
   ```bash
   git clone [`git_repo`](https://github.com/HEAM275/Unit_converter.git)
   cd conversor-unidades

2. **Crea y activa un entorno virtual con uv**
    ```bash
    uv venv
    source .venv/bin/activate # Windows --> .venv\Scripts\activate

3. **Instala las dependencias**

    ```bash
    uv add ó uv pip install -r requirements.txt

- Si aún no tienes un requirements.txt, puedes crearlo con:

    uv pip freeze > requirements.txt

    o uv pip install fastapi uvicorn jinja2

4. **Ejecutar el servidor**

    ```bash
    uvicorn app.main:app --reload

5. **Abre tu navegador**
    Visita http://127.0.1:8000 o localhost:8000

##  Roadmap link 

[`roadmap link`](https://roadmap.sh/projects/unit-converter)
