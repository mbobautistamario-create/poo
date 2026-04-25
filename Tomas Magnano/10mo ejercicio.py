import random

class auto:
    
    def __init__(self,piloto,velocidad):
        self.piloto =piloto
        self.velocidad=velocidad
        self.distancia_recorrida=0

    def  manejar(self):
        avance= random.randint(self.velocidad, self.velocidad +10)
        self.distancia_recorrida +=avance
        print(f"¡{self.piloto} se hace notar!! (+{avance} metros)")

    def need_for_speed(self):
        suerte=random.randint(1,10)
        if suerte > 2:
            avance= random.randint(self.velocidad +15, self.velocidad +30)
            self. distancia_recorrida +=avance
            print(f"¡{self.piloto} LO DA TODO DE SIIII!!!! (+{avance}metros)")
        else:
            print(f"¡NOOOOOOOO! {self.piloto} al forzar el motor se produce un sobre calentamiento provocando que no avance nada")
    
    def progreso (self,meta):
        pista="-" * 20
        posicion=int((self.distancia_recorrida / meta) *20)
        if posicion > 20: 
            posicion=20
        pista_lista=list(pista) 
        if posicion <20:
            pista_lista[posicion]="🏍"
        else:
            pista_lista[-1]= "🏁"
        print(f"{self.piloto.ljust(10)}: {''.join(pista_lista)} ({self.distancia_recorrida}m)")
            
nombre_u=input("ingrese nombre del corredor: ")
jugador=auto(nombre_u,10)
rival1=auto("franchesco",12)
rival2=auto("mate",11)

meta=200
carrera_activa=True

while carrera_activa:
    print(f" la situacion de la carrera (meta: {meta}m)")
    jugador.mostrar_progreso(meta)
    rival1.mostrar_progreso(meta)
    rival2.mostrar_progreso(meta)

    print("1. manejar tranqui")
    print("2. andar al mango")
    op = int(input("¿Qué haras?: "))

    if op == 1:
        jugador.manejar()
    elif op == 2:
        jugador.need_for_speed()
    else:
        print("tiraste cualquiera y terminaste sacandote la zapatilla (perdiste tiempo...)")

    print("losrivales se mueven")
    rival1.conducir.normal()
    rival2.conducir.normal()

    if jugador.distancia_recorrida>=meta:
        print(f"FELICIDADES {jugador.piloto} GANASTEEEEEEEEEEEE")
        carrera_activa=False
    elif rival1.distancia_recorrida>=meta or rival2.distancia_recorrida>=meta:
        ganador=rival1.piloto if rival1.distancia_recorrida>=meta else rival2.piloto 
        print(f"el ganador es{ganador}")
        carrera_activa=False

print("Game Over")              
