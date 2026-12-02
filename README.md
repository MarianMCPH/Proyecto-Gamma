# Kolden – Portal de Terreno y Movilidad

Sistema web desarrollado para Frío y Agroindustria SpA (FYAG), compuesto por un panel administrativo web y una aplicación móvil PWA para gestionar órdenes de trabajo, actividades en terreno, inventario, evidencias y solicitudes de insumos.

## Tecnologías utilizadas

- Python 3.12
- Django 6.1.3
- MySQL 8.0
- HTML5, CSS3 y JavaScript
- Bootstrap 5
- Clever Cloud (alojamiento y base de datos)
- Clever Cloud Cellar (almacenamiento de evidencias)
- Gunicorn y WhiteNoise
- Git y GitHub

## Requisitos previos

Antes de instalar el proyecto, se necesita tener:

- Python 3.12 instalado.
- Git instalado.
- Acceso a una base de datos MySQL configurada.
- Credenciales de Clever Cloud MySQL y Cellar, si se utilizarán los servicios de producción.

## Instalación del proyecto

### 1. Clonar el repositorio

Abrir una terminal y ejecutar:

```bash
git clone https://github.com/MarianMCPH/Proyecto-Gamma.git
```

Ingresar a la carpeta:

```bash
cd Proyecto-Gamma
```

Cambiar a la rama principal:

```bash
git checkout main
```

### 2. Crear el entorno virtual

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows:

```bash
.venv\Scripts\activate
```

### 3. Instalar las dependencias

Con el entorno virtual activo, ejecutar:

```bash
pip install -r requirements.txt
```

## Configuración del archivo .env

Crear un archivo llamado `.env` en la carpeta principal del proyecto, al mismo nivel que `manage.py`.

El archivo debe contener las variables necesarias para conectar la base de datos MySQL y el almacenamiento de archivos Cellar.

Ejemplo de configuración:

```env
# Base de datos MySQL en Clever Cloud
DB_NAME=nombre_de_la_base_de_datos
DB_USER=usuario_mysql
DB_PASSWORD=contraseña_mysql
DB_HOST=servidor_mysql
DB_PORT=3306

# Almacenamiento de objetos Clever Cloud Cellar
CELLAR_HOST=cellar-c2.services.clever-cloud.com
CELLAR_KEY_ID=identificador_de_acceso
CELLAR_KEY_SECRET=clave_secreta
CELLAR_BUCKET_NAME=proyecto-gamma-evidencias
```

**Importante:**
- Reemplazar los valores de ejemplo por las credenciales correspondientes.
- No compartir el archivo `.env`.
- No subir credenciales ni claves privadas a GitHub.
- El archivo `.env` debe estar incluido en `.gitignore`.

## Ejecutar el proyecto localmente

Una vez instaladas las dependencias y configuradas las variables de entorno, iniciar el servidor de desarrollo:

```bash
python manage.py runserver
```

Abrir el navegador e ingresar a:

```text
http://127.0.0.1:8000/
```

## Estructura general del proyecto

| Carpeta | Descripción |
|---|---|
| `config/` | Configuración principal de Django. |
| `apps/core/` | Funciones compartidas y panel principal. |
| `apps/usuarios/` | Gestión de usuarios y roles. |
| `apps/obras/` | Clientes y órdenes de trabajo. |
| `apps/inventario/` | Materiales, stock y kits. |
| `apps/pwa/` | Funciones de la aplicación móvil y sincronización. |
| `apps/admin_web/` | Vistas administrativas y auditoría. |
| `templates/` | Plantillas HTML. |
| `static/` | Archivos CSS, JavaScript e imágenes. |

## Despliegue

El sistema se encuentra preparado para ejecutarse en Clever Cloud.

El entorno de producción utiliza Python 3.12, Django, Gunicorn, WhiteNoise, MySQL y Clever Cloud Cellar.

La aplicación web está vinculada al repositorio GitHub `Proyecto-Gamma`, utilizando la rama principal `main`.

## Consideraciones

- No subir archivos `.env` al repositorio.
- Mantener protegidas las credenciales de MySQL y Cellar.
- Revisar las migraciones antes de realizar cambios en los modelos.
- Probar las modificaciones antes de publicarlas en producción.
- Consultar el Manual Técnico de Despliegue para obtener información adicional sobre configuración, despliegue y mantenimiento.