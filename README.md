# actividad_m7l5

Se crean las tablas en una base de datos sqlite, corriendo el archivo seed_data.

# Reflexión sobre ORM vs SQL

## ¿Qué ventajas encuentras en usar el ORM frente a SQL tradicional?

- Permite escribir consultas usando Python en lugar de SQL.
- Es más legible y fácil de mantener.
- Evita errores de sintaxis SQL.
- Es independiente del motor de base de datos (portabilidad).
- Protege contra inyecciones SQL automáticamente.

## ¿En qué situaciones te parece útil ejecutar SQL directamente desde Django?

- Cuando necesitas consultas muy complejas o específicas.
- Para optimizar rendimiento en queries pesadas.
- Cuando el ORM no soporta fácilmente cierta operación.
- Para usar funciones avanzadas propias del motor de base de datos.

## ¿Qué dificultades encontraste al trabajar con consultas más avanzadas?

- Aprender los distintos filtros (__gt, __lt, __icontains, etc.).
- Entender cómo funcionan annotate y aggregate.
- Saber cuándo usar values() vs only().
- Manejar correctamente consultas SQL crudas sin errores.