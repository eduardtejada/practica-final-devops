# Imagen base oficial ligera de Python
FROM python:3.12-alpine

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la aplicación
COPY app.py .

# Exponer el puerto de la aplicación
EXPOSE 5000

# Comando para iniciar el servidor web con Gunicorn (usa PORT de Render si existe)
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-5000} app:app"]
