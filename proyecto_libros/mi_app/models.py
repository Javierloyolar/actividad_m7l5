from django.db import models

class Libro(models.Model):
    titulo = models.CharField(max_length=100)
    autor = models.CharField(max_length=50)
    paginas = models.IntegerField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo  # Para que se vea bonito en admin/shell