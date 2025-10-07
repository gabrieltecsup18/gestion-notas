from django.db import models

class Estudiante(models.Model):
    nombre = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    foto = models.ImageField(upload_to='estudiantes_fotos/', null=True, blank=True)

    def __str__(self):
        return self.nombre

class Evaluacion(models.Model):
    ESTADOS = [
        ('A', 'Aprobado'),
        ('R', 'Reprobado'),
        ('P', 'Pendiente'),
    ]
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name='evaluaciones')
    curso = models.CharField(max_length=200)
    nota = models.DecimalField(max_digits=5, decimal_places=2)
    estado = models.CharField(max_length=1, choices=ESTADOS, default='P')
    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.curso} - {self.estudiante.nombre}"

