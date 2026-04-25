#Ejercicio 8: DUELO EN LA ARENA
"""En una arena de combate se enfrentan dos personajes: uno controlado por el usuario y otro controlado por el
sistema.
Cada personaje posee ciertas características que determinan su capacidad de resistir ataques y de causar daño.
Durante el combate, el usuario puede decidir qué acción realizar en su turno, mientras que el oponente
responde automáticamente.
A medida que transcurre el enfrentamiento, se debe poder observar el estado de cada participante. El combate
finaliza cuando uno de los personajes ya no puede continuar."""
import random
class Personaje:
    def __init__(self, nombre, salud, ataque):
        self.nombre = nombre
        self.salud = salud
        self.ataque = ataque

    def atacar(self, oponente):
        oponente.salud -= self.ataque
        print(f"{self.nombre} ataca a {oponente.nombre} causando {self.ataque} de daño.")

    def esta_vivo(self):
        return self.salud > 0