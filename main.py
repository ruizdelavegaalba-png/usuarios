# Importamos las clases que vamos a usar
from contenidos import Pelicula, Serie, Podcast, Directo
from usuarios import Suscriptor, Moderador

# a. Un contenido de cada tipo
peli = Pelicula('Dune', 2024, 155, True, [9, 8], 'Villeneuve', 'Ciencia ficción', ['Zendaya'])
serie = Serie('Friends', 1994, 2000, False, [7, 8], 10, 24, False)
podcast = Podcast('La Pija y la Quinqui', 2025, 60, False, [6], 'Carlos', 'Humor', 3)
directo = Directo('Final LoL', 2026, 180, False, [5], 'Ibai', 25000, 'Juegos')

# b. Tres suscriptores
alba = Suscriptor('alba', 'clavemuylarga', 2005, peli, True, {})
pepe = Suscriptor('pepe', '1234', 1999, serie, False, {})
laura = Suscriptor('laura', 'clave123', 2000, podcast, False, {})

# c. Un moderador que cierra el directo
mod = Moderador('admin', 'admin12345', 1990, 3, 0)
mod.cerrar_directo(directo)

# d. Estadísticas
contenidos = [peli, serie, podcast, directo]

# i. Duración total
total = 0
for c in contenidos:
    total += c.duracion_minutos
print('Duración total:', total)

# ii. Mejor puntuación media
mejor = contenidos[0]
for c in contenidos:
    if c.calcular_puntuacion_media() > mejor.calcular_puntuacion_media():
        mejor = c
print('Mejor:', mejor.titulo)

# iii. Peor puntuación media
peor = contenidos[0]
for c in contenidos:
    if c.calcular_puntuacion_media() < peor.calcular_puntuacion_media():
        peor = c
print('Peor:', peor.titulo)