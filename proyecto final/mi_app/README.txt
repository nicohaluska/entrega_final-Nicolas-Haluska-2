# BlogPlayground

Proyecto desarrollado con Django para el curso de CoderHouse.

## Descripción

BlogPlayground es una aplicación web donde los usuarios pueden publicar y comentar reseñas de películas.
La página permite visualizar publicaciones sin necesidad de iniciar sesión, pero para crear posts o comentar es necesario estar registrado y logueado.

El objetivo del proyecto es aplicar conceptos fundamentales de Django como modelos, vistas, templates, autenticación de usuarios y CRUD.

---

## Funcionalidades

* Visualizar reseñas de películas
* Crear publicaciones (solo usuarios autenticados)
* Comentar publicaciones
* Sistema de autenticación:

  * Login
  * Logout
  * Registro de usuarios
* Página "About" con información del proyecto
* Búsqueda de publicaciones
* CRUD de posts (crear, leer, actualizar y eliminar)

---

## Modelos

El proyecto cuenta con los siguientes modelos principales:

* **Post**
  Representa una reseña de película con:

  * título
  * subtítulo
  * contenido
  * imagen
  * fecha
  * autor

* **Comentario**
  Permite a los usuarios comentar una publicación.

* **Perfil**
  Información adicional del usuario como avatar o biografía.

---

## Tecnologías utilizadas

* Python
* Django
* SQLite
* HTML
* CKEditor
* Django Auth

---

## Instalación y ejecución

1. Clonar el repositorio:

git clone https://github.com/tuusuario/blogplayground.git

2. Entrar al proyecto:

cd blogplayground

3. Instalar dependencias:

pip install django
pip install pillow
pip install django-ckeditor

4. Ejecutar migraciones:

python manage.py makemigrations
python manage.py migrate

5. Crear superusuario:

python manage.py createsuperuser

6. Ejecutar servidor:

python manage.py runserver

Luego abrir en el navegador:

http://127.0.0.1:8000/

---

## Autor

Proyecto realizado por Nicolás Haluska para el curso de Python y Django en CoderHouse.
