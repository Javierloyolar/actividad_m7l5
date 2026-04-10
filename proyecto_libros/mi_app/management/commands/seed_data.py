from django.core.management.base import BaseCommand
from mi_app.models import Libro


class Command(BaseCommand):
    help = 'Carga datos iniciales de libros (seed)'

    def handle(self, *args, **kwargs):
        # Limpia la tabla (opcional)
        Libro.objects.all().delete()

        # Crear libros
        libros = [
            {
                "titulo": "Cien años de soledad",
                "autor": "Gabriel García Márquez",
                "paginas": 417,
                "disponible": True
            },
            {
                "titulo": "El amor en los tiempos del cólera",
                "autor": "Gabriel García Márquez",
                "paginas": 348,
                "disponible": True
            },
            {
                "titulo": "Rayuela",
                "autor": "Julio Cortázar",
                "paginas": 300,
                "disponible": False
            },
            {
                "titulo": "El túnel",
                "autor": "Ernesto Sabato",
                "paginas": 150,
                "disponible": True
            },
            {
                "titulo": "Libro corto",
                "autor": "Autor X",
                "paginas": 80,
                "disponible": True
            }
        ]

        for libro in libros:
            Libro.objects.create(**libro)

        self.stdout.write(self.style.SUCCESS('✅ Datos cargados correctamente'))