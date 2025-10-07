from django.contrib import admin
from .models import Estudiante, Evaluacion

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('id','nombre','email')
    search_fields = ('nombre','email')

@admin.register(Evaluacion)
class EvaluacionAdmin(admin.ModelAdmin):
    list_display = ('id','curso','estudiante','nota','estado','fecha')
    list_filter = ('estado','curso')
    search_fields = ('curso','estudiante__nombre')

