import numpy as np
class colaSecuencial:
    __arre: np.ndarray
    __inicio: int
    __final: int
    __cantidad: int
    __dimension: int
    #crear
    def __init__(self, dim=10):
        self.__dimension=dim
        self.__arre= np.empty(dim, dtype=object) #arreglo de tamaño fijo
        self.__inicio=0
        self.__final=0
        self.__cantidad=0
    #vacía
    def vacia(self):
        return self.__cantidad == 0
    #insertar
    def encolar(self, unElemento):
        if self.__cantidad < self.__dimension:
            self.__arre[self.__final]= unElemento
            self.__final= (self.__final + 1) % self.__dimension
            self.__cantidad += 1
        else:
            print("Cola llena")
    #suprimir
    def desencolar(self):
        if not self.vacia():  #if self.__cantidad > 0:
            unElemento= self.__arre[self.__inicio]
            self.__inicio= (self.__inicio + 1) % self.__dimension
            self.__cantidad -= 1
            return unElemento
        else:
            print("Cola vacia")
            return None
    #recorrer
    def recorrer(self):
        if not self.vacia():
            i= self.__inicio
            for _ in range(self.__cantidad):
                print(self.__arre[i])
                i= (i + 1) % self.__dimension
    #otros que nadie pidió
    def colaLlena(self):
        return self.__cantidad == self.__dimension
    
    def verFrente(self):
        if not self.vacia():
            return self.__arre[self.__inicio]
        else:
            print("Cola vacia")
            return None
        
if __name__ == "__main__":
    cola = colaSecuencial(dim=3)

    print("--- 1. Encolar hasta llenar ---")
    cola.encolar("A")
    cola.encolar("B")
    cola.encolar("C")
    cola.encolar("D")  # Debe avisar: Cola llena

    print("\n--- 2. Ver frente y recorrer ---")
    print("Frente:", cola.verFrente())  # A
    cola.recorrer()  # A, B, C

    print("\n--- 3. Desencolar (FIFO) ---")
    print("Sale:", cola.desencolar())  # A
    print("Sale:", cola.desencolar())  # B

    print("\n--- 4. Probar rotación circular ---")
    cola.encolar("X")
    cola.encolar("Y")
    cola.recorrer()  # C, X, Y

    print("\n--- 5. Vaciar completamente ---")
    cola.desencolar()  # C
    cola.desencolar()  # X
    cola.desencolar()  # Y
    cola.desencolar()  # Debe avisar: Cola vacia
    