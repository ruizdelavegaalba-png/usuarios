#Clase padre de todos los contenidos
class Contenido:
    #Constructor con los atributos
    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones):
        self.titulo = titulo
        self.anyo_lanzamiento = anyo_lanzamiento
        self.duracion_minutos = duracion_minutos
        self.premium = premium
        self.valoraciones = valoraciones

    #Devuelve true si se lanzo en 2025 o 2026
    def es_novedad(self): 
        if self.anyo_lanzamiento == 2025 or self.anyo_lanzamiento == 2026:
            return True
        else: 
            return False 

    #Devuelve la media de las valoraciones (0.0 si no hay ninguna)
    def calcular_puntuacion_media(self):
        if len(self.valoraciones) == 0:
            return 0.0
        return sum(self.valoraciones) / len(self.valoraciones)

    #texto que se muestra al imprimir 
    def __str__(self):
        return f'[Contenido] {self.titulo} ({self.anyo_lanzamiento})'

#Pelicula: hereda de contenido
class Pelicula(Contenido):
    #Contructor: atributos del padre + los suyos
    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones, director, genero, reparto):
        super().__init__(titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones)
        self.director = director
        self.genero = genero
        self.reparto = reparto

    #Devuelve true si el actor está en el reparto
    def participa_actor(self, nombre_actor):
        return nombre_actor in self.reparto

    #Texto al imprimir la película
    def __str__(self):
        return f'[Pelicula] {self.titulo}, dirigida por {self.director} ({self.calcular_puntuacion_media()} /10)'

    # Serie: hereda de Contenido
class Serie(Contenido):
    # Constructor: atributos del padre + los suyos
    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones,
                num_temporadas, episodios_por_temporada, en_emision):
        super().__init__(titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones)
        self.num_temporadas = num_temporadas
        self.episodios_por_temporada = episodios_por_temporada
        self.en_emision = en_emision

    # Devuelve el total de episodios (temporadas x episodios por temporada)
    def get_total_episodios(self):
        return self.num_temporadas * self.episodios_por_temporada

    # Texto al imprimir la serie
    def __str__(self):
        return f'[Serie] {self.titulo} - {self.num_temporadas} temporadas'

# Podcast: hereda de Contenido
class Podcast(Contenido):
    # Constructor: atributos del padre + los suyos
    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones,
                presentador, tematica, num_invitados):
        super().__init__(titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones)
        self.presentador = presentador
        self.tematica = tematica
        self.num_invitados = num_invitados

    # Devuelve True si hay más de 2 invitados
    def tiene_tertulia(self):
        return self.num_invitados > 2

    # Texto al imprimir el podcast
    def __str__(self):
        return f'[Podcast] {self.titulo}, con {self.presentador}'

# Directo: hereda de Contenido
class Directo(Contenido):
    # Constructor: atributos del padre + los suyos
    def __init__(self, titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones,
                streamer, espectadores_actuales, categoria):
        super().__init__(titulo, anyo_lanzamiento, duracion_minutos, premium, valoraciones)
        self.streamer = streamer
        self.espectadores_actuales = espectadores_actuales
        self.categoria = categoria

    # Devuelve True si tiene más de 10000 espectadores
    def es_viral(self):
        return self.espectadores_actuales > 10000

    # Texto al imprimir el directo
    def __str__(self):
        return f'[Directo] {self.titulo}, por {self.streamer} ({self.espectadores_actuales} espectadores)'

