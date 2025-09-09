# Create your models here.
# Modelos
from django.db import models

#Creamos la clase clientes
# Atributo -> Configuración de la base de datos (CharField es el tipo de dato)
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True) #Unique= Es único en la BD > PK
    telefono = models.CharField(max_length=15, blank = True) # blank = True > Puede quedar vacia la información

    def __str__(self):
        return self.nombre

# 1) django-admin startproject clientes
# 2) cd clientes
# 3) python manage.py startapp clientesApp
# Aquí debemos ingresar a clientes>settings.py y cambiar los ajustes, segun la BD a utilizar
# Y luego en models.py crear el modelo
# Una vez creado el modelo de la BD, hacemos la migración
# 4) python manage.py makemigrations
# 5) python manage.py migrate
# 6) python manage.py createsuperuser     Valeria  1234 vale@gmail.com