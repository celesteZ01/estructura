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
    #otros que nadie pidió
    def pilaLlena(self):
        return self.__tope == self.__dimension

    def verTope(self):
        if not self.pilaVacia():
            return self.__arre[self.__tope - 1]
        else:
            print("Pila vacia")
            return None