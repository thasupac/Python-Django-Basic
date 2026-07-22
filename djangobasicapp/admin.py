from django.contrib import admin
from .models import Person

# Register your models here.
admin.site.register(Person)  ##ทำให้ Model Person สามารถเข้าถึงได้ใน Admin
