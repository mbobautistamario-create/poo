import random
class cofre:
    def __init__(self):
        self.abierto=False
        self.contenido=random.randint(2,15)
    
    def estado(self):
        if  self.abierto:
            return f"cofre abierto (encontraste {self.contenido} monedas)"
        else:
            print("cerrado")
    def apertura(self):
        if not self.abierto:
            self.abierto=True
            print("¡¡¡KACHIKA!!! abres el cofre ")
        else:
            print("el cofre ya estaba abierto pero se aprecia la emocion 🤝🏿")

class explorador:
    def __init__(self,nombre):
        self.nombre=nombre
        self.toda_money=0

    def recolecta(self,cofre):
        if cofre.abierto:
            if cofre.contenido >0:
                print(f"recogiste {cofre.contenido} monedas")
                self.toda_money +=cofre.contenido
                cofre.contenido=0
            else:
                print("estaba vacio el cofre pe")
        else:
            print("a vo te dicen vision de marvel o porque trata de agarra cosas de un cofre cerrado😂😂?")        

nombre_u=input("ingrese el nombre del pj: ")
jugador=explorador(nombre_u)
sigue=1
while sigue !=0:
    cofre_actual=cofre()
    cofreton=True
    while cofreton:
        print(f"el cofre est {cofre_actual.estado()}")
        print(f"la cantidad de monedas que tiene  {jugador.nombre} es: {jugador.toda_money}")
        print("1. intentar abrir cofre")
        print("2. recojer monedas")
        print("3. seguir adelante")
        print("0. escapar de la cueva")
        op=int(input("ingrese una de las opciones: "))

        if op==1:
            cofre_actual.apertura()
        elif op==2:
            jugador.recolecta(cofre_actual)
        elif op==3:
            print("decides seguir adelante...")
            cofreton=False
        elif op==0:
            print("decides que has tenido suficiente y corres hacia tu hogar")
            cofreton=False
            sigue=0
        else:
            print("opcion no valida")
print(f"en resumen {jugador.nombre} consiguio extraer de la cueva {jugador.toda_money} monedas de oro")
print("Game over")                            

 