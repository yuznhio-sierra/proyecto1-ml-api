# Proyecto 1 — ML Deployment con FastAPI

Proyecto didáctico para introducir conceptos fundamentales de deployment de modelos de Machine Learning como servicios web.

## Objetivos de aprendizaje

- Comprender arquitectura cliente-servidor.
- Introducción a HTTP, endpoints, GET y POST.
- Construcción de APIs con FastAPI.
- Validación de datos con Pydantic.
- Serialización de modelos con joblib.
- Servir un modelo de scikit-learn mediante una API local.
- Testing usando navegador, `/docs`, `curl` y `requests`.

## Estructura del proyecto

- `train.py` → entrena y serializa el modelo (`model.pkl`)
- `app.py` → API FastAPI para servir predicciones
- `test_api.py` → cliente Python usando `requests`
- `requirements.txt` → dependencias del proyecto

## Instalación

Clonar repositorio:

```bash
git clone <repo-url>
cd proyecto1-ml-api
```

Crear entorno virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar el proyecto

Entrenar modelo:

```bash
python train.py
```

Levantar API:

```bash
uvicorn app:app --reload
```

Abrir documentación interactiva:

```text
http://127.0.0.1:8000/docs
```

## Testing

Cliente Python:

```bash
python test_api.py
```

Ejemplo con curl:

```bash
curl -X POST \
http://127.0.0.1:8000/predict \
-H "Content-Type: application/json" \
-d '{
"sepal_length":5.1,
"sepal_width":3.5,
"petal_length":1.4,
"petal_width":0.2
}'
```

## Contexto didáctico

Este proyecto forma parte de una ruta progresiva de aprendizaje:

1. API local (FastAPI)
2. Dockerización del servicio
3. Deployment cloud