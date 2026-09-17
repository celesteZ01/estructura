#Ejercicio1: 
#Conciderando el TAD pila, representacion encadenada.
#Construya el objeto de datos e implemente solo las operaciones suprimir() y pilaVacia().

class nodo:
    __elem: object
    __sig: object
    
    def __init__(self, elem):
        self.__elem= elem
        self.__sig= None
        
    def getElem(self):
        return self.__elem
    
    def getSig(self):
        return self.__sig
    
    def setElem(self, elem):
        self.__elem= elem
        
    def setSig(self, sig):
        self.__sig= sig
        
class pilaEncadenada:
    __tope: nodo
    __cant: int
    
    def __init__(self):
        self.__tope= None
        self.__cant= 0
    
    def pilaVacia(self):
        return self.__cant == 0
    
    def suprimir(self):
        if not self.pilaVacia():
            unElem= self.__tope.getElem()
            self.__tope= self.__tope.getSig()
            self.__cant -= 1
            return unElem
        else:
            print("Pila vacía")
            return None

        
#Ejercicio2:
#contruya un algoritmo que, haciendo uso de un Tad adecuado, permita simular durante
#5 horas el comportamiento de pagos de pensiones, teniendo en cuenta que existen dos cajeros
#Los tiempos de atencion de esos son: 6 y 4 minutos en promedio. Ademas, la frecuencia de llegada
#de pensionados es de 3 minutos.
#a) Fundamente la eleccion del Tad usado para resolver la problematica planteada.
#b) Construya el objeto de dato.
#c) Implemte la operacion insertar_elem().
#d) Una vez finalizada la simulacion, infique la cantidad de pensiones que atendio cada cajero.

#Respuesta a:
#Se utiliza el TAD cola debido a su comportamiento FIFO(primero en entrar, primero en salir)
#lo cual garantiza que las personas sean atendidas estrictamente por orden de llegada.
#Respuesta b: nodo y clase
class nodo:
    __elem: object
    __sig: object
    
    def __init__(self, elem):
        self.__elem= elem
        self.__sig= None
        
    def getElem(self):
        return self.__elem
    
    def getSig(self):
        return self.__sig
    
    def setElem(self, elem):
        self.__elem= elem
        
    def setSig (self, sig):
        self.__sig= sig
        
class ColaEnlazada:
    __inicio: nodo
    __final: nodo
    __cant: int
    
    def __init__(self):
        self.__inicio= None
        self.__final= None
        self.__cant= 0
        
#Respuesta c: insertar()
    def vacia(self):
        return self.__cant == 0

    def insertar_elem(self, unElem):
        nuevo= nodo(unElem)
        if self.vacia():
           self.__inicio= nuevo
        else:
            self.__final.setSig(nuevo)
        self.__final= nuevo
        self.__cant += 1
        
    def suprimir_elem(self):
        if not self.vacia():
            unElem=self.__inicio.getElem()
            self.__inicio= self.__inicio.getSig()
            self.__cant -= 1
            if self.__inicio == None:
                self.__final= None
            return unElem
        else:
            print("Cola vacía.")
            return None
        
def simulacion():
    cola=ColaEnlazada() #La fila de los viejitos
    #hay dos cajeros y se inicilizan en 0
    cajero1= 0
    cajero2= 0
    atencion_c1=0
    atencion_c2=0
        
    #5 horas → 300 minutos
    for minuto in range (1, 301): #porque 1, 3001 y no 0, 300?
        #cada 3 min llega un viejito
        if ((minuto % 3) == 0): #si el numero que hay en el for es divisible por 3? o como es esa condición?
            cola.insertar_elem(f"Pensionado llega en el minuto {minuto}")
            
        #si el cajero está ocupado, se descuenta el minuto de atención
        if cajero1 > 0:
            cajero1 -= 1
        if cajero2 > 0:
            cajero2 -= 1
            
        #si el cajero1 está libre y hay gente esperando, se suprime el primero en fila.
        if cajero1 == 0 and not cola.vacia():
            cola.suprimir_elem() 
            cajero1= 6 #el cajero1 tarda 6 min en atender
            atencion_c1 += 1
                
        #si el cajero2 está libre y hay gente esperando, se suprime el primero en fila.
        if cajero2 == 0 and not cola.vacia():
            cola.suprimir_elem()
            cajero2= 4 # este tarda 4 min en atender
            atencion_c2 += 1
        
    totalP=atencion_c1+atencion_c2        
    #resultados al finalizar el for (los 300 minutos) 
    print("Fin de la simulación")
    print(f"Cajero 1: atendió a {atencion_c1} pensionados.")
    print(f"Cajero 2: atendió a {atencion_c2} pensionados.")
    print(f"Total de pensionados atendidos {totalP}")

        
if __name__ == "__main__":
    simulacion()
    
#Ejercicio3: Considere trabajar con el TAD lista, representacon secuencial procesada por contenido (o sea ordenada)
#a)implemete el objeto de dato e implete la operacion buscar_elmento().

import numpy as np
#objeto de dato
class listaSec:
    __cant:  int
    __max: int
    __arreglo: np.ndarray
    
    def __init__ (self, max: int):
        self.__cant= 0
        self.__max= max
        self.__arreglo= np.array([None]*max, dtype=object)
    
    #buscar elemento. -- busqueda binaria --
    def buscar_elemento(self, elemB: int):
        izq= 0
        der= self.__cant -1
        while izq <= der:
            medio= (izq + der) // 2
            if self.__arreglo[medio] == elemB:
                return medio
            elif self.__arreglo[medio] < elemB:
                izq= medio +1
            else:
                der= medio -1
        return -1