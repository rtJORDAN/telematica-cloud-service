# Imagen base ligera de Python
FROM python:3.12-slim

# Carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copia primero las dependencias
COPY requirements.txt .

# Instala las dependencias del proyecto
RUN pip install --no-cache-dir -r requirements.txt

# Copia el resto de archivos de la aplicación
COPY . .

# Puerto usado por el servicio
EXPOSE 8000

# Comando de ejecución en modo producción
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
