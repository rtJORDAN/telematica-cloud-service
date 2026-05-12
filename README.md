# Telemática Cloud Service

Proyecto desarrollado para el **Examen 3 de Telemática**.

Este repositorio contiene un servicio web construido con **Python + Flask**, ejecutado en producción mediante **Gunicorn** y desplegado dentro de un **contenedor Docker**.

El objetivo principal del proyecto es demostrar un flujo de despliegue reproducible, documentado y funcional, donde el servicio pueda construirse desde un `Dockerfile`, ejecutarse en un servidor en la nube y permanecer activo de forma estable.

---

## Autor

**Jordan Restrepo Tobón**

Asignatura: **Telemática**

---

## Objetivo del proyecto

Diseñar e implementar un servicio telemático web que:

- Sea consumible desde un navegador.
- Se despliegue usando contenedores Docker.
- Tenga un proceso de construcción automatizado mediante `Dockerfile`.
- Esté almacenado y versionado en un repositorio GitHub.
- Cuente con documentación técnica para su despliegue y operación.
- Mantenga el contenedor estable y persistente en el servidor.

---

## Tecnologías utilizadas

- **Python 3.12**
- **Flask**
- **Gunicorn**
- **Docker**
- **GitHub**
- **Ubuntu Server**
- **AWS EC2**

---

## Descripción del servicio

La aplicación expone dos rutas principales:

### Página principal

```text
/
```

Muestra una interfaz web desarrollada para el proyecto, con información del servicio, el estudiante y las tecnologías utilizadas.

### Endpoint de salud

```text
/health
```

Permite verificar que la aplicación se encuentra activa y respondiendo correctamente.

Ejemplo de respuesta:

```json
{
  "message": "Servicio funcionando correctamente",
  "service": "telematica-cloud-service",
  "status": "ok"
}
```

---

## Estructura del proyecto

```text
telematica-cloud-service/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

---

## Función de cada archivo
gunicorn==22.0.0
```

### `Dockerfile`

Automatiza todo el proceso de construcción de la imagen Docker:

1. Usa una imagen base de Python.
2. Define la carpeta de trabajo.
3. Copia las dependencias.
4. Instala los paquetes requeridos.
5. Copia el código fuente.
6. Expone el puerto `8000`.
7. Ejecuta la aplicación con Gunicorn.

### `.dockerignore`

Evita copiar archivos innecesarios al contenedor, como:

- `.git`
- archivos temporales
- entornos virtuales
- caché de Python

### `templates/index.html`

Contiene la plantilla HTML de la página principal.

### `static/style.css`

Contiene los estilos visuales de la interfaz.

---

## Requisitos previos para despliegue

Para desplegar este servicio en un servidor se necesita:

- Ubuntu Server o distribución Linux equivalente.
- Docker instalado.
- Git instalado.
- Acceso a internet para clonar el repositorio y descargar dependencias.
- Puerto `8000` habilitado en el firewall o grupo de seguridad del servidor.

---

## Instalación de Docker y Git en Ubuntu

```bash
sudo apt update
sudo apt install docker.io git -y
```

Activar Docker:

git clone https://github.com/rtJORDAN/telematica-cloud-service.git
cd telematica-cloud-service
```

---

## Construcción de la imagen Docker

Desde la raíz del proyecto ejecutar:

```bash
sudo docker build -t telematica-cloud-service:v01 .
```

Verificar que la imagen fue creada:

```bash
sudo docker image ls
```

Debe aparecer una imagen similar a:

### Explicación del comando
- `--restart unless-stopped`: reinicia el contenedor automáticamente salvo que se detenga manualmente.
- `-p 8000:8000`: publica el puerto `8000` del host hacia el puerto `8000` del contenedor.
- `telematica-cloud-service:v01`: imagen utilizada para crear el contenedor.

---

## Verificar contenedor activo

```bash
sudo docker ps
```

Debe aparecer un contenedor similar a:

```text
telematica-service   Up   0.0.0.0:8000->8000/tcp
```

---

## Verificar política de persistencia

```bash
sudo docker inspect -f '{{ .HostConfig.RestartPolicy.Name }}' telematica-service
```

La respuesta esperada es:

```text
unless-stopped
```

---

## Prueba de persistencia del contenedor

Reiniciar el servicio Docker:

```bash
sudo systemctl restart docker
```

Verificar que el contenedor vuelve a quedar activo:

```bash
sudo docker ps
```

Comprobar nuevamente el servicio:

```bash
curl http://localhost:8000/health
```

---

## Acceder al servicio desde navegador

Desde un navegador web:

```text
http://IP_PUBLICA_DEL_SERVIDOR:8000
```

Ejemplo:

```text
http://13.221.165.2:8000
```

---

## Consultar el endpoint de salud

Desde navegador:

```text
http://IP_PUBLICA_DEL_SERVIDOR:8000/health
```

Desde terminal:

```bash
curl http://localhost:8000/health
```

Respuesta esperada:

```json
{
  "message": "Servicio funcionando correctamente",
  "service": "telematica-cloud-service",
  "status": "ok"
}
```

---

## Consultar logs del contenedor

```bash
sudo docker logs telematica-service
```

Para seguirlos en tiempo real:

```bash
sudo docker logs -f telematica-service
```

---

## Detener el contenedor

```bash
sudo docker stop telematica-service
```

---

## Iniciar el contenedor nuevamente

```bash
sudo docker start telematica-service
```

---

## Eliminar el contenedor

```bash
sudo docker rm telematica-service
```

---

## Eliminar la imagen Docker

```bash
sudo docker rmi telematica-cloud-service:v01
```

---

## Reconstrucción después de modificar el código

Cuando se hagan cambios en:

- `app.py`
- `templates/index.html`
- `static/style.css`
- dependencias

se debe reconstruir la imagen y recrear el contenedor.

### Proceso recomendado

```bash
sudo docker build -t telematica-cloud-service:v01 .
sudo docker stop telematica-service
sudo docker rm telematica-service
sudo docker run -d \
  --name telematica-service \
  --restart unless-stopped \
  -p 8000:8000 \
  telematica-cloud-service:v01
```

---

## Verificación rápida del despliegue

Comandos útiles:

```bash
sudo docker image ls
sudo docker ps
curl http://localhost:8000
curl http://localhost:8000/health
```

---

## Configuración del servidor en AWS

Para permitir acceso externo al servicio se debe configurar el grupo de seguridad de la instancia EC2 con:

| Tipo | Puerto | Origen |
|------|--------|--------|
| SSH | 22 | IP del administrador |
| TCP personalizado | 8000 | 0.0.0.0/0 |

---

## Arquitectura de despliegue

```text
Usuario final
     │
     ▼
Navegador Web
     │
     ▼
IP pública del servidor AWS : 8000
     │
     ▼
Contenedor Docker
     │
     ▼
Aplicación Flask ejecutada con Gunicorn
```

---

## Trazabilidad y repositorio

El código fuente del proyecto está almacenado en GitHub para permitir:

- Versionamiento del desarrollo.
- Registro de cambios.
- Reutilización del proyecto.
- Trabajo colaborativo.
- Despliegue reproducible en servidores externos.

Repositorio:

```text
https://github.com/rtJORDAN/telematica-cloud-service
```

---

## Estado final del servicio

El proyecto queda desplegado con:

- Imagen Docker construida desde `Dockerfile`.
- Contenedor persistente con reinicio automático.
- Servicio web accesible por navegador.
- Endpoint `/health` funcional.
- Código versionado en GitHub.
- Documentación completa de despliegue y administración.

---

## Licencia

Proyecto académico desarrollado con fines educativos para la asignatura de Telemática.
- `-d`: ejecuta el contenedor en segundo plano.
- `--name telematica-service`: asigna un nombre al contenedor.

  telematica-cloud-service:v01
```
```text
telematica-cloud-service   v01
  -p 8000:8000 \
```

  --restart unless-stopped \
---
El contenedor debe levantarse con política de reinicio para mantener persistencia:
  --name telematica-service \

```bash
sudo docker run -d \

## Ejecución del contenedor

```bash

```bash
sudo systemctl enable docker
sudo systemctl start docker
## Clonar el repositorio
```


Verificar instalación:

---

```bash
```
docker --version
git --version
sudo systemctl status docker

```text
Flask==3.0.3


Lista las dependencias de Python necesarias:
### `app.py`

### `requirements.txt`
Contiene la aplicación Flask y define:


- La ruta principal `/`
- El endpoint `/health`
- La configuración base del servicio

