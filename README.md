# Proyecto: Mesa de Ayuda - Evaluación 2 🚀

Aplicación web desarrollada con Python y el framework Django para la gestión de solicitudes de soporte. Este proyecto fue creado como parte de la Evaluación Sumativa 2 de la asignatura Programación Backend.

## 📋 Descripción del Proyecto

La aplicación permite a los usuarios (estudiantes) registrarse y crear "solicitudes" o "tickets" de ayuda, los cuales pueden ser categorizados y priorizados. Cada usuario tiene una vista personal de sus propias solicitudes y puede gestionar su ciclo de vida desde la creación hasta el cierre.

## ✨ Funcionalidades Principales

* **Autenticación de Usuarios**: Sistema completo de Registro, Inicio y Cierre de sesión.
* **Gestión de Solicitudes (CRUD)**: Los usuarios autenticados pueden crear, listar, editar y cerrar sus propias solicitudes.
* **Seguridad por Usuario**: Las vistas están protegidas para que un usuario no pueda ver ni modificar las solicitudes de otro.
* **Feedback al Usuario**: Se utilizan mensajes dinámicos para informar al usuario sobre el resultado de sus acciones (ej: "Solicitud creada con éxito").
* **Panel de Administración**: Se utiliza el panel de administrador de Django para gestionar entidades globales como las "Categorías".

## 🛠️ Guía de Instalación y Puesta en Marcha

Para ejecutar este proyecto en un entorno local, sigue estos pasos:

1.  **Clonar el Repositorio**
    ```bash
    git clone [https://github.com/AxelVillacap/evaluacion2-mesadeayuda.git](https://github.com/AxelVillacap/evaluacion2-mesadeayuda.git)
    cd evaluacion2-mesadeayuda
    ```

2.  **Crear y Activar el Entorno Virtual**
    Esto aísla las dependencias del proyecto.
    ```bash
    # Crear el entorno
    python -m venv entorno_eval2

    # Activar en Windows
    .\entorno_eval2\Scripts\activate
    ```

3.  **Instalar Dependencias**
    El archivo `requirements.txt` contiene todas las librerías necesarias.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configurar Variables de Entorno**
    Este proyecto utiliza un archivo `.env` para manejar datos sensibles.
    * Renombra o copia el archivo `.env.example` a `.env`.
    * Abre el archivo `.env` y asigna una `SECRET_KEY` única y segura. Puedes usar un generador online de claves de Django.

5.  **Aplicar las Migraciones**
    Este comando creará la base de datos `db.sqlite3` y las tablas necesarias.
    ```bash
    python manage.py migrate
    ```

6.  **Crear un Superusuario (Administrador)**
    Este usuario es crucial para la configuración inicial del sistema.
    ```bash
    python manage.py createsuperuser
    ```
    Sigue las instrucciones para asignarle un nombre de usuario, email y contraseña.

7.  **¡Ejecutar el Servidor!**
    ```bash
    python manage.py runserver
    ```
    La aplicación estará disponible en `http://127.0.0.1:8000/`.

## 🚀 Cómo Usar la Aplicación

Existen dos roles principales en esta aplicación: el **Usuario Normal** y el **Superusuario (Administrador)**.

### 1. Configuración Inicial (Como Superusuario)

Para que la aplicación funcione correctamente, el primer paso después de la instalación es configurar las **Categorías** de las solicitudes.

1.  Ve al panel de administración: `http://127.0.0.1:8000/admin`
2.  Inicia sesión con los datos del **superusuario** que creaste.
3.  Busca la sección "SOPORTE" y haz clic en "Categorias".
4.  Añade algunas categorías que los usuarios podrán seleccionar al crear una solicitud. Por ejemplo: `Soporte Técnico`, `Problemas de Red`, `Consultas Académicas`.

### 2. Flujo de un Usuario Normal

1.  **Registro**: Cualquier persona puede crear una cuenta desde la página de `login`, haciendo clic en el enlace para registrarse.
2.  **Inicio de Sesión**: Una vez registrado, el usuario puede iniciar sesión con sus credenciales.
3.  **Crear Solicitud**: En la página principal, el usuario verá un botón para crear una nueva solicitud. Al hacerlo, podrá asignarle un título, una descripción, y seleccionar una de las **categorías** creadas por el administrador.
4.  **Gestionar Solicitudes**: El usuario solo verá en su panel las solicitudes que él mismo ha creado. Desde ahí podrá **editarlas** para cambiar su contenido o **cerrarlas** cuando el problema esté resuelto.

---

## 🤔 Preguntas Frecuentes y Errores Comunes (FAQ)

#### P: Al cerrar sesión o usar el botón "atrás" del navegador, me aparece un error "Forbidden (403) CSRF verification failed". ¿Está rota la aplicación?

**R: No, ¡todo lo contrario!** Este error es una **característica de seguridad** de Django. Significa que el `token` de seguridad de tu formulario ha expirado (por temas de tiempo o por usar una página "vieja" del historial del navegador). Esto previene ataques maliciosos. Simplemente vuelve a la página principal o a la de login para continuar. Es una señal de que la aplicación es segura.

#### P: ¿Por qué el superusuario también puede crear y ver solicitudes como un usuario normal?

**R:** Un superusuario en Django es, fundamentalmente, un usuario que tiene todos los permisos activados. Sigue siendo un usuario del sistema, por lo que puede realizar todas las acciones de un usuario normal (crear sus propias solicitudes) **además** de tener acceso al panel de administración. No son dos cuentas separadas, sino una sola cuenta con dos roles.

#### P: Creé una solicitud, cerré sesión y al volver a entrar con otro usuario, ¡la solicitud no está! ¿Se borró?

**R: No, no se borró.** La seguridad de la aplicación está diseñada para que **cada usuario solo pueda ver las solicitudes que él mismo ha creado**. Si inicias sesión con un usuario diferente, verás la lista de solicitudes de ese usuario, que estará vacía si aún no ha creado ninguna. Para ver la solicitud original, debes iniciar sesión con la cuenta que la creó.
