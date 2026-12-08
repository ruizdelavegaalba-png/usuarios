# Importamos la clase Directo del módulo contenidos (contenidos.py)
# para poder comprobar en cerrar_directo() si un objeto es un Directo
from contenidos import Directo

# Clase padre de todas las cuentas
class Cuenta:
    # Constructor con los atributos comunes
    def __init__(self, nombre_usuario, contrasenya, anyo_nacimiento):
        self.nombre_usuario = nombre_usuario
        self.contrasenya = contrasenya
        self.anyo_nacimiento = anyo_nacimiento

    # Devuelve True si la contraseña tiene más de 10 caracteres
    def contrasenya_segura(self):
        return len(self.contrasenya) > 10

    # Texto al imprimir la cuenta
    def __str__(self):
        return f'@{self.nombre_usuario}'

    # Suscriptor: hereda de Cuenta
class Suscriptor(Cuenta):
    # Constructor: atributos del padre + los suyos
    def __init__(self, nombre_usuario, contrasenya, anyo_nacimiento,
                contenido_actual, premium, valoraciones):
        super().__init__(nombre_usuario, contrasenya, anyo_nacimiento)
        self.contenido_actual = contenido_actual   # objeto Contenido que está viendo
        self.premium = premium
        self.valoraciones = valoraciones           # diccionario {Contenido: puntuación}

    # Devuelve True si puede ver el contenido actual
        def puede_ver_contenido(self):
            if self.contenido_actual.premium == False:
                return True
            elif self.premium == True:
                return True
            else:
                return False

    # Valora un contenido con una puntuación de 0 a 10
    def valorar(self, contenido, puntuacion):
        # a. Si el contenido es premium y el usuario no, no puede verlo
        if contenido.premium and not self.premium:
            raise Exception('No puedes ver este contenido porque es premium')

        # b. La puntuación tiene que estar entre 0 y 10
        if puntuacion < 0 or puntuacion > 10:
            raise Exception('La puntuación debe estar entre 0 y 10')

        # c. Guardar la valoración
        self.valoraciones[contenido] = puntuacion   # en el diccionario del suscriptor
        contenido.valoraciones.append(puntuacion)    # en la lista del contenido

    # Texto al imprimir el suscriptor
    def __str__(self):
        return f'Suscriptor @{self.nombre_usuario}'

    # Moderador: hereda de Cuenta
class Moderador(Cuenta):
    # Constructor: atributos del padre + los suyos
    def __init__(self, nombre_usuario, contrasenya, anyo_nacimiento,
                nivel_acceso, reportes_resueltos):
        super().__init__(nombre_usuario, contrasenya, anyo_nacimiento)
        self.nivel_acceso = nivel_acceso
        self.reportes_resueltos = reportes_resueltos

    # Cierra un directo: espectadores a 0 y un reporte más
    def cerrar_directo(self, directo):
        # a. Comprobar que es un Directo
        if not isinstance(directo, Directo):
            raise Exception('Solo se pueden cerrar contenidos de tipo Directo')

        # b. Poner los espectadores a 0
        directo.espectadores_actuales = 0

        # c. Sumar 1 a los reportes resueltos
        self.reportes_resueltos += 1

    # Texto al imprimir el moderador
    def __str__(self):
        return f'Moderador @{self.nombre_usuario} (Nivel {self.nivel_acceso})'