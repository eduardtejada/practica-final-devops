# Práctica Final DevOps: CI/CD con GitHub Actions

Aplicación web **"¡Hola Mundo!"** en Python (Flask + Gunicorn) con pruebas unitarias, Dockerfile y pipeline CI/CD automático en GitHub Actions hacia Docker Hub y Render.com.

## Estructura del Proyecto

```text
practica-final-devops/
├── .github/
│   └── workflows/
│       └── deploy.yml   # Pipeline CI/CD (dependencias -> pruebas -> Docker Hub -> Render)
├── app.py               # Aplicación web Flask ("¡Hola Mundo!")
├── test_app.py          # Pruebas unitarias (unittest)
├── requirements.txt     # Dependencias de Python
├── Dockerfile           # Imagen Docker basada en python:3.12-alpine
├── .dockerignore
├── .gitignore
└── README.md
```

## Pipeline CI/CD (al hacer `push` a `main`)

1. Instalar dependencias (`pip install -r requirements.txt`)
2. Ejecutar pruebas unitarias (`python -m unittest test_app.py -v`)
3. Construir y subir la imagen Docker a Docker Hub
4. Desplegar automáticamente a producción en Render.com
