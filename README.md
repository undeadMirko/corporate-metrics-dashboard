# corporate-metrics-dashboard

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)
![Angular](https://img.shields.io/badge/angular-%23DD0031.svg?style=for-the-badge&logo=angular&logoColor=white)
![Postgres](https://img.shields.io/badge/postgres-%23316192.svg?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/nginx-%23009639.svg?style=for-the-badge&logo=nginx&logoColor=white)

## Contexto de Negocio
Este proyecto implementa un Dashboard de métricas corporativas y recursos cloud para monitoreo interno. Los datos son confidenciales, por lo que el sistema exige Autenticación (JWT) y Control de Acceso Basado en Roles (RBAC). 
- **Roles:** `ADMIN`, `MANAGER`, `USER`.
- **Métricas:** Variables numéricas con categorías, regiones, y trazabilidad de dueño.

## Lógica del Procesamiento y Flujo

1. El usuario se autentica en el Frontend (Angular) y recibe un JWT.
2. Todas las peticiones al Backend (Django) incluyen este token.
3. El Backend aplica un **Middleware de Correlation ID**, generando un ID único para trazabilidad en logs estructurados.
4. Si ocurre un error, el `rfc7807_exception_handler` captura la excepción y retorna el formato estandarizado `Problem Details`.
5. Los permisos de RBAC validan si el usuario puede escribir (Admins/Managers) o solo leer (Users).

## Despliegue Cloud (Guía de Instalación)

La arquitectura soporta AWS (EC2) o Azure mediante un entorno Dockerizado unificado y proxy inverso Nginx.

### Entorno Local (Un solo comando)
```bash
docker-compose up --build -d
```
Esto inicializará:
1. Base de datos PostgreSQL (`:5432`)
2. Backend Django (`:8000`) - Accesible a través de Nginx en `/api/`
3. Frontend Angular (`:80`) - Accesible en `http://localhost/`

### Entorno Producción (AWS EC2)
1. Levantar una instancia EC2 (Amazon Linux o Ubuntu).
2. Instalar Docker y Docker Compose.
3. Clonar este repositorio.
4. Configurar las variables de entorno (`.env`) con las credenciales productivas de RDS/PostgreSQL si aplica, y `SECRET_KEY`.
5. Ejecutar `docker-compose -f docker-compose.prod.yml up -d` (crear el archivo heredando de docker-compose base o usar el mismo). Nginx servirá todo en el puerto 80/443 de la IP Pública de la EC2.

## Endpoints de Monitoreo
- **Health Check:** `http://localhost/api/health/` (Utilizado por ALB/Target Groups en AWS).
