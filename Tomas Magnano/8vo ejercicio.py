import random
class gladiator:
    
    def __init__(self,nombre,vida,daño):
        self.nombre=nombre
        self.vida=vida
        self.daño=daño
        self.cubierto=False
        self.puede_cubrirse=True
    
    def  atacar(self,objetivo):
        self.puede_cubrirse=True
        puntuacion_daño=random.randint(self.daño - 5, self.daño + 5)
        print(f"¡{self.nombre} ATACA A  {objetivo.nombre}!")   
        objetivo.recibir_daño(puntuacion_daño)

    def cubrirse (self):
        if self.puede_cubrirse:
            self.cubierto=True
            self.puede_cubrirse=False
            print(f"¡{self.nombre} levanta sus brazos retando al oponente a romper su guardia ")
        else:
            print(f"¡ {self.nombre} estas cansado pero el combate siguee!!!!")

    def recibir_daño(self,cantidad):
        if self.cubierto:
            cantidad = cantidad // 6
            print(f"¡detienes el impacto! pero todavia sientes el impacto de su golpe {cantidad}")
            self.cubierto=False
        self.vida -= cantidad
        if self.vida < 0: self.vida = 0
        print(f"vida de {self.nombre} quedo en: {self.vida} ")

    def  vive(self):
        return self.vida > 0

nombre_u=input("ingrese el nombre de su fiel guerrero: ")
jugador=gladiator(nombre_u,100,15)
oponente=gladiator("Leonidas",100,18)       

fight=True
while fight :
    print("1. atacar")
    print("2. cubrirse")
    print("3. huir")
    op=int(input("ingrese la opcion que desee: "))
    if op == 1:
        jugador.atacar(oponente)
    elif op == 2:
        jugador.cubrirse()
    elif op == 3:
        print("¿huir? EN UNA PELEA DE VERDAD NO SE PUEDE ESCAPAR")
    else:print("el dolor en tus brazos no te permite levantarlos para bloquear")
    
    if not oponente.vive():
        print(f"el reinado de {oponente.nombre} a acabado por fin... el pueblo es libre. Logras cumplir tu sueño")
        fight=False

    if fight:
        print(f"Es turno de {oponente.nombre}")
        if oponente.vida <30 and oponente.puede_cubrirse:
            oponente.cubrirse()
        else:
            oponente.atacar(jugador)
        
        if not jugador.vive():
            print(f"{jugador.nombre} no has podido liberar a tu pueblo, fallaste a tu mision y a tu proposito, caes con el ferviente deseo de ver un pueblo libre. El cual no pudiste conseguir ")
            fight=False

print("\nGAME OVER")            

