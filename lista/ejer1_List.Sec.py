# piden lista con uno de sus metodos y por la parte de los TAD una aplicación o algo así
# representacion de lista secuencial con arreglo
import numpy as np

class ListaSecuencial:
    __cantidad: int
    __maximo: int
    __arreglo: np.ndarray
    
    def __init__(self, max: int):
        self.__cantidad= 0
        self.__maximo= max
        self.__arreglo= np.array([None]*max, dtype= object) #exclusivamente de numeros np.empty(max, dtype=it)
        
    def vacia (self):
        return self.__cantidad == 0
    
    def llena (self):
        return self.__cantidad == self.__maximo
    
    def insertar (self, elem: int):
        if not self.llena():
            self.__arreglo[self.__cantidad] = elem
            self.__cantidad += 1
        else: 
            print("Lista llena")
    
    def insertarPorPosicion (self, pos: int, elem: int): #sirev para meter un elememnto en cualq pos valida. (al principio, al medio o al final.)
        if not self.llena():
            if 0 <= pos <= self.__cantidad: #verifica que la posición pedida sea valida.. que sea mayor que 0 y menor que el tamañon del arreglo.
                    for i in range(self.__cantidad, pos, -1):
                        #copia el elememnto anterior en una pos a la derecha para liberar el espacio
                        self.__arreglo[i]= self.__arreglo[i-1] 
                    #insertar el nuevo dato en la posicion liberada
                    self.__arreglo[pos]= elem
                    self.__cantidad +=1
            else:
                print("La posición está fura del rango del arreglo")
        else:
            print(f"Lista llena. El elemento {elem} no se puede insertar.")  
    
    def suprimir (self, pos: int):
        if self.vacia(): #si no hay nada cargado no se puede borrar nada
            print("Lista vacía. mo se puede suprimir")
            return None
        #La posicion a borrar tiene que ser de 0 hasta self__cantidad -1
        if 0 <= pos < self.__cantidad:
            eliminado= self.__arreglo[pos]
            #corrimiento hacia la izquierda usando el indice i
            for i in range (pos, self.__cantidad -1):
                self.__arreglo[i]= self.__arreglo[i+1]
                #ahora hay un elemento menos
            self.__cantidad -= 1
            self.__arreglo[self.__cantidad]= None #limpiamos la última celda
            return eliminado
        else:
            print("Indice fuera de rango para suprimir")
                
    def recuperar (self, pos: int):
        if 0 <= pos < self.__cantidad:
            return self.__arreglo[pos]
        else:
            print("Posicion fuera de rango")
            return None
        
    def buscar (self, elem: int):
        #retorna el indice donde se  encuentra el elemento, si no lo encuentra retorna -1
        i= 0
        while i < self.__cantidad and self.__arreglo[i] != elem:
            i += 1
        if i < self.__cantidad and self.__arreglo[i] == elem:
            return i
        return -1

    def primerElemento(self):
        if not self.vacia():
            return self.__arreglo[0]
        print("Lista vacía. No hay primer elemento.")
        return None
    
    def ultimoElemento(self):
        if not self.vacia():
            return self.__arreglo[self.__cantidad-1]
        print("Lista vacía. No hay último elemento.")
        return None
    
    #el siguiente y anterior no van en lista secuencial.... ? creo que si, porque es una lista secuencial y no enlazada, entonces no hay punteros a los elementos siguientes o anteriores, pero se puede calcular la posición siguiente o anterior según la posición actual.
    def siguiente(self, pos: int):
        #retorna la posicion sig a pos si existe.. según la catedra debe ser menor a la última posición activa
        if 0 <= pos < self.__cantidad - 1:
            return pos + 1
        print("No hay elemento siguiente.")
        return None
    
    def anterior (self, pos: int):
        #retorna la posicion anterior a pos si existe.. según la catedra debe ser mayor al inicio (0)
        if 0 < pos < self.__cantidad:
            return pos - 1
        print("No hay elemento anterior.")
        return None
    
    def recorrer (self):
        if self.vacia():
            print("Lista vacía.")
        else:
            for i in range(self.__cantidad):
                print(f"Elemento en posición {i}: {self.__arreglo[i]}")
    
    
   #después lo pruebo 
if __name__ == "__main__":
    lista = ListaSecuencial(max=6)

    # 1. Cargar datos
    lista.insertar(10)
    lista.insertar(20)
    lista.insertar(30)
    lista.insertarPorPosicion(1, 99) # Inserta en medio: [10, 99, 20, 30]

    # 2. Recorrer
    lista.recorrer()

    # 3. Probar Siguiente y Anterior
    p = 1
    print(f"\nElemento en posición {p}: {lista.recuperar(p)}")
    
    pos_sig = lista.siguiente(p)
    if pos_sig is not None:
        print(f"Siguiente posición ({pos_sig}) tiene: {lista.recuperar(pos_sig)}")

    pos_ant = lista.anterior(p)
    if pos_ant is not None:
        print(f"Anterior posición ({pos_ant}) tiene: {lista.recuperar(pos_ant)}")

    # 4. Probar Suprimir
    print("\nSuprimiendo posición 2...")
    lista.suprimir(2)
    lista.recorrer()