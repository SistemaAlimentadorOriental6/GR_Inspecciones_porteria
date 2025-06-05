# Seguimiento de inspecciones 

Este sistema permite llevar el seguimiento de las inspecciones que se hacen en la portería, con esto se evidencia que sí se está llevando a cabo el procedimiento de tocar el botón al momento de salir.

## Tecnologías utilizadas
- **Python 3.x** – Lenguaje de programación principal.
- **Flask 3.1.0** – Framework web ligero para desarrollo backend.
- **Flask-Bcrypt** – Para cifrado seguro de contraseñas.
- **Flask-Login** – Manejo de autenticación y sesiones de usuarios.
- **Flask-SQLAlchemy** – ORM para manejar la base de datos desde Python.
- **SQLAlchemy** – Toolkit para bases de datos SQL.
- **Jinja2** – Motor de plantillas utilizado por Flask.
- **PyMySQL** o **pyodbc** – Conectores para bases de datos MySQL o SQL Server.
- **python-dotenv** – Manejo de variables de entorno desde un archivo `.env`.
- **passlib** – Librería para manejo de contraseñas con múltiples algoritmos.
- **Bootstrap (opcional)**

## Estructura del Proyecto
El proyecto se organiza en carpetas siguiendo la estructura de Django:
```
app/
│── static/
│──templates/
    │── inc/
    │── sorteo/  
│── __init__.py  
│── auth.py  
│── main.py
│── models.py    
│── env/
│── static/
    │── evidencias
│── .env
│── gitignore
│── config.txt
│── README.md
│── requirements.txt
│── wsgi.py
```

## Arquitectura del Sistema
El sistema está desarrollado en Flask siguiendo el patrón MVC:
- **Modelos**: Definidos con SQLAlchemy para interactuar con la base de datos.
- **Controladores**: Manejados en los archivos `auth.py` y `main.py`.
- **Vistas**: Plantillas HTML renderizadas con Jinja2.

## Base de Datos
El sistema gestiona los registros de inspección mediante las siguiente tabla:
- `registros_sorteo`: Almacena información sobre la persona inspeccionada.

### Creación de la Base de Datos
La tabla donde se guardará la información de la persona inspeccionada, se debe crear en la base de datos donde está el proyecto del carro taller ya que están comparten los mismos usuarios.

```sql
CREATE TABLE `registros_sorteo` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `cedula` varchar(20) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `cargo` varchar(100) NOT NULL,
  `fecha` date NOT NULL,
  `hora` time NOT NULL,
  `observaciones` varchar(500) DEFAULT NULL,
  `vigilante_id` int(11) DEFAULT NULL,
  `ruta_imagen` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `vigilante_id` (`vigilante_id`),
  CONSTRAINT `registros_sorteo_ibfk_1` FOREIGN KEY (`vigilante_id`) REFERENCES `auth_user` (`id`)
) 

```

## Respaldo de la Información
Se recomienda realizar backups cada 8 días (o 2 veces en la semana si hay un alto volumen de registros) para garantizar la seguridad de la información.

## Instalación y Configuración
1. Clona el repositorio:
   ```bash
   git clone https://github.com/JhonatanUsugaSao6/Seguimiento-Inspecciones-
   ```
2. Instala las dependencias:
   ```bash
   SECRET_KEY = tu-clave-seguridad

    DEBUG = False

    ALLOWED_HOSTS = localhost, 127.0.0.1

    # Base de datos SQL Server (Siesa)
    ENGINE_SQL=tu-engine-siesa
    NAME_SQL=tu-tabla
    USER_SQL=tu-usuario
    PASSWORD_SQL=tu-contraseña
    HOST_SQL=tu-host
    PORT_SQL=tu-puerto
    DRIVER=tu-drive-odbc

    # Base de datos MySQL (Default)
    ENGINE_MYSQL=tu-engine
    NAME_MYSQL=tu-tabla
    USER_MYSQL=tu-usuario
    PASSWORD_MYSQL=tu-contraseña
    HOST_MYSQL=tu-host
    PORT_MYSQL=tu-puerto
    INIT=SET sql_mode='STRICT_TRANS_TABLES'
   ```

3. Crear archivo .env y activarlo:
   ```bash
   pip install -r requirements.txt
    .\env\Scripts\activate     
   ```

4. Inicia el servidor:
   ```bash
    python wsgi.py
    ```


