import numpy as np
class pilaSecuencial:
    __arre: np.ndarray
    __dimension: int
    __tope: int
    #crear
    def __init__(self, dim=10):
        self.__dimension= dim
        self.__arre= np.empty(dim, dtype=object) #arreglo de tamaño fijo
        self.__tope= 0 #cant de elementos actuales
    #vacía
    def vacia(self):
        return self.__tope == 0    
    #insertar
    def apilar(self, unElemento):
        if self.__tope < self.__dimension:
            self.__arre[self.__tope]= unElemento
            self.__tope += 1
        else:
            print("Pila llena")
    #suprimir
    def desapilar(self):
        if self.__tope > 0:
            self.__tope -= 1
            return self.__arre[self.__tope]
        else:
            print("Pila vacia")
            return None
    #recorrer
    def recorrer(self):
        for i in range(self.__tope -1, -1, -1):
            print(self.__arre[i])
    #para consultar que disco está en el tope de la pila (sin sacarlo)
    def verTope(self):
        if not self.vacia():
            return self.__arre[self.__tope - 1]
        
def hanoi ():
    n= int(input("Ingrese la cantidad de discos: "))
    #crear las 3 torres
    pila1=pilaSecuencial(dim=n) #instanciar clase 
    pila2=pilaSecuencial(dim=n)
    pila3=pilaSecuencial(dim=n)
    #cargar la torre 1
    for disco in range(n, 0, -1):
        pila1.apilar(disco)
    torres ={
        1: pila1,
        2: pila2,
        3: pila3
    }
    jugadas=0
    
    while not (pila1.vacia() and pila2.vacia()): #mientras la pila 1 y 2 no estén vacías entra al bucle
        print ("\n" + "="*30) #aestetico
        print ("---Estado actual de las torres---")
        print ("Torre1:"); pila1.recorrer()
        print ("Torre2:"); pila2.recorrer()
        print ("Torre3:"); pila3.recorrer()
        print ("="*30) #aestetico
        
        origen=int(input("Ingrese la torre de origen (1, 2 o 3): "))
        destino=int(input("Ingrese la torre de destino (1, 2 o 3): "))
        #validar que las torres ingresadas sean válidas
        if origen not in (1, 2, 3) or destino not in (1,2 ,3):
            print("Torre inválida. Intente de nuevo.")
            continue
        #si elige una torre vacía, no hay disco que mover
        if torres[origen].vacia():
            print(f"La torre de origen {origen} está vacía. Intente de nuevo.")
            continue
        
        disco_origen = torres[origen].verTope()
        disco_destino = torres[destino].verTope()
        #validar que no se coloque un disco más grande sobre uno más pequeño
        if not torres[destino].vacia():
            if disco_origen > disco_destino:
                print("No se puede colocar un disco más grande sobre uno más pequeño.")
                continue
        
        #mover el disco
        ficha = torres[origen].desapilar()
        torres[destino].apilar(ficha)
        jugadas += 1
        print(f"Se movió el disco {ficha} de la torre {origen} a la torre {destino}.")
    
    #cuando la torre 1 y 2 estén vacías, significa que todos los discos están en la torre 3
    num= (2**n) -1
    print ("\n" + "-♥"*30) #aestetico
    print(f"¡Juego completado! Se realizaron {jugadas} jugadas.")
    if jugadas == num:
        print("¡Felicidades! Has resuelto el juego en el número mínimo de movimientos.")
    else:
        print(f"Podrías haberlo hecho en {num} movimientos.")
    
if __name__ == "__main__":
    hanoi()