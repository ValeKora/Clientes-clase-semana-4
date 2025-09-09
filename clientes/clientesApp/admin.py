from django.contrib import admin
# Importamos todo lo de models
from .models import *

# Register your models here.
#Creamos una anotaciones para que los clientes se registre en el Admin
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    # Qué columnas queremos que se vean en el admin
    list_display = ('nombre', 'correo', 'telefono')
    # Aquí definimos que tenga una barra de buscador, en este caso busca por Nombre y por Correo
    search_fields = ('nombre','correo')


# Ahora lanzamos python manage.py runserver
# En el URL colocamos /admin  http://127.0.0.1:8000/admin/ e ingresamos con la cuenta del superuser 
# User: Valeria, Password: 1234