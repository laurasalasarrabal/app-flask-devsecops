# EXAMEN PRÁCTICO – DEVSECOPS

**Alumna:** Laura Salas Arrabal  
**Grupo:** 2º ASIR  
**Servidor:** Sauron – Debian 13

## 1. Imagen Docker propia

Creamos una imagen Docker propia basada en Python sobre Debian mediante un Dockerfile. Instalamos las dependencias necesarias para ejecutar nuestra aplicación Flask utilizando Gunicorn.

Publicamos la imagen en GitHub Container Registry (GHCR) para automatizar su distribución y despliegue.

## 2. Aplicación Flask, CRUD y API REST

Desarrollamos una aplicación de gestión de tareas que permite realizar las cuatro operaciones CRUD:

- Create: crear tareas.
- Read: consultar tareas.
- Update: modificar tareas.
- Delete: eliminar tareas.

Utilizamos SQLite como base de datos, con una entidad llamada tareas que contiene un identificador y un nombre.

Almacenamos la base de datos en un volumen persistente de Docker para conservar la información durante las actualizaciones de la aplicación.

También desarrollamos una API REST que permite consultar las tareas almacenadas en formato JSON.

## 3. Administración mediante Adminer y Portainer

Utilizamos Portainer para administrar y comprobar el estado de los contenedores Docker.

Desplegamos Adminer en un contenedor independiente y restringimos su acceso mediante un túnel SSH de Bitvise. Queda pendiente resolver la autenticación de Adminer con SQLite.

## 4. Dominios y HTTPS mediante Caddy

Configuramos los registros DNS en Nominalia para publicar nuestra aplicación y la API.

Utilizamos Caddy como proxy inverso y gestor automático de certificados HTTPS mediante Let's Encrypt, sin utilizar Nginx Proxy Manager en la configuración final.

## 5. Automatización CI/CD mediante GitHub Actions

Implementamos un pipeline compuesto por cinco etapas:

| Etapa | Herramienta | Función |
|---|---|---|
| Lint | Ruff y Hadolint | Validación del código Python y Dockerfile. |
| Test | Pytest | Ejecución de pruebas automatizadas. |
| Build | Docker y GHCR | Construcción y publicación de la imagen. |
| Scan | Trivy | Detección de vulnerabilidades críticas. |
| Deploy | SSH y Docker Compose | Despliegue automático en el VPS. |

Realizamos una modificación visible en la aplicación y comprobamos que GitHub Actions despliega automáticamente la nueva versión sin necesidad de ejecutar comandos Docker manualmente.

## 6. Herramientas y medidas de seguridad

- **Trivy:** análisis de vulnerabilidades en imágenes Docker y dependencias.
- **Ruff:** análisis estático del código Python.
- **Hadolint:** validación del Dockerfile y comprobación de buenas prácticas.
- **Pytest:** comprobación automática del funcionamiento de la aplicación.
- **Caddy y Let's Encrypt:** cifrado de las comunicaciones mediante HTTPS.
- **GitHub Secrets:** almacenamiento protegido de credenciales.
- **SSH:** autenticación mediante claves y despliegue remoto.
- **Docker:** aislamiento de servicios mediante contenedores y redes.
- **Consultas SQL parametrizadas:** prevención de inyecciones SQL.
- **Restricciones por IP:** control de acceso a determinados servicios.

## 7. Demostración de vulnerabilidades

Introducimos intencionadamente una versión vulnerable de Django en una rama de pruebas independiente.

Trivy detectó, entre otras, las siguientes vulnerabilidades:

- CVE-2022-28347.
- CVE-2025-64459.

Ambas tienen identificadores CVE diferentes y están relacionadas con inyecciones SQL.

El análisis devolvió un código de salida 1, provocando el fallo de la etapa Scan. La rama de pruebas no fue desplegada en producción.

Posteriormente, volvimos a la rama main, sin la dependencia vulnerable, y comprobamos el funcionamiento satisfactorio del pipeline.

## 8. Enlaces definitivos

**Repositorio GitHub:**

https://github.com/laurasalasarrabal/app-flask-devsecops

**Ejecución del pipeline CI/CD:**

https://github.com/laurasalasarrabal/app-flask-devsecops/actions/runs/48776502249

**Imagen Docker publicada en GHCR:**

https://github.com/laurasalasarrabal/app-flask-devsecops/pkgs/container/app-flask-devsecops

**Aplicación Flask:**

https://app.morgate.es

**API REST:**

https://api.morgate.es

**Health check:**

https://app.morgate.es/health

**Portainer:**

https://portainer.morgaven.es

**Adminer mediante túnel SSH:**

http://127.0.0.1:8095

## 9. Conclusión

Durante este proyecto hemos desarrollado y desplegado una aplicación Flask con una base de datos persistente, operaciones CRUD y una API REST.

Hemos integrado herramientas de seguridad y automatización mediante Docker, Caddy, Trivy y GitHub Actions, demostrando tanto el despliegue automático de nuevas versiones como la detección de dependencias vulnerables.

De esta manera, hemos aplicado los principales conceptos de DevSecOps, integrando el desarrollo, la seguridad y las operaciones dentro de un mismo proceso automatizado.
