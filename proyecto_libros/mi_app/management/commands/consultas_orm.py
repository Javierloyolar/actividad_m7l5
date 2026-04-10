from mi_app.models import Libro
from django.db import connection
from django.db.models import Count


# =========================
# 1. RECUPERACIÓN DE REGISTROS
# =========================

print("\n=== TODOS LOS LIBROS ===")
libros = Libro.objects.all()
for l in libros:
    print(l.titulo)

print("\n=== LIBROS DE GABRIEL GARCÍA MÁRQUEZ ===")
libros_gabo = Libro.objects.filter(autor="Gabriel García Márquez")
for l in libros_gabo:
    print(l.titulo)

print("\n=== LIBROS CON MÁS DE 200 PÁGINAS ===")
libros_200 = Libro.objects.filter(paginas__gt=200)
for l in libros_200:
    print(l.titulo)


# =========================
# 2. FILTROS Y EXCLUSIONES
# =========================

print("\n=== LIBROS DISPONIBLES ===")
libros_disponibles = Libro.objects.filter(disponible=True)
for l in libros_disponibles:
    print(l.titulo)

print("\n=== LIBROS CON MÁS DE 100 PÁGINAS ===")
libros_mas_100 = Libro.objects.exclude(paginas__lt=100)
for l in libros_mas_100:
    print(l.titulo)


# =========================
# 3. CONSULTAS PERSONALIZADAS CON SQL
# =========================

print("\n=== LIBROS ORDENADOS (SQL RAW) ===")
libros_ordenados = Libro.objects.raw(
    "SELECT * FROM mi_app_libro ORDER BY titulo ASC"
)
for l in libros_ordenados:
    print(l.titulo)


print("\n=== CANTIDAD DE LIBROS POR AUTOR (SQL) ===")
with connection.cursor() as cursor:
    cursor.execute("""
        SELECT autor, COUNT(*) as cantidad
        FROM mi_app_libro
        GROUP BY autor
    """)
    
    resultados = cursor.fetchall()
    
    for fila in resultados:
        autor = fila[0]
        cantidad = fila[1]
        print(f"Autor: {autor} - Libros: {cantidad}")


# =========================
# 4. CAMPOS ESPECÍFICOS Y ANOTACIONES
# =========================

print("\n=== SOLO TÍTULOS ===")
titulos = Libro.objects.values("titulo")
for t in titulos:
    print(t["titulo"])


print("\n=== LIBROS POR AUTOR (ORM) ===")
libros_por_autor = Libro.objects.values("autor").annotate(
    cantidad=Count("id")
)

for item in libros_por_autor:
    print(f"Autor: {item['autor']} - Cantidad: {item['cantidad']}")