#Ejercicio2: Construya un algoritmo que, haciendo uso de un Tad adecuado permita simular durante 6 hs, el
#comportamiento del pago de haberes, teniendo en cuenta que existen dos cajeros.
#Los tiempos de atencion de estos son: 5 y 3 minutos en promedio. Ademas, la frecuenca de llegada de pensionados es de 2 min.
#a)implemente solo la operacion suprimir_elem()
#b) Una vez finalizada la simulacion, indique la cantidad de personas que atendio cada cajero.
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
        
class colaEnlazada():
    __inicio: nodo
    __final: nodo
    __cant: int
    
    def __init__(self):
        self.__inicio= None
        self.__final= None
        self.__cant= 0
    
    def vacia(self):
        return self.__cant == 0
    
    def insertar(self, unElem):
        nuevo= nodo(unElem)
        if self.vacia():
           self.__inicio=nuevo
        else:
            self.__final.setSig(nuevo) 
        self.__final=nuevo
        self.__cant += 1
        
    def suprimir(self):
        if not self.vacia():
            unElem=self.__inicio.getElem()
            self.__inicio=self.__inicio.getSig()
            self.__cant -= 1
            if self.__inicio==None:
                self.__final=None
            return unElem
        else:
            print("Cola vacía.")
            return None
        
def simulacion():
    cola= colaEnlazada()
    caj1=0
    caj2=0
    at1=0
    at2=0
    for minuto in range (1, 361): #6horas → 360min
        if (minuto % 2) == 0:
            cola.insertar(f"llega en el minuto {minuto}")
        
        if caj1 > 0:
            caj1 -= 1
        if caj2 > 0:
            caj2 -= 1
            
        if caj1 == 0 and not cola.vacia():
            cola.suprimir()
            caj1= 5
            at1 += 1
        if caj2 == 0 and not cola.vacia():
            cola.suprimir()
            caj2= 3
            at2 += 1
    total=at1+at2
    print("Fin de la simulación.")
    print(f"Cajero 1: {at1}")
    print(f"Cajero 2: {at2}")
    print(f"total: {total}")
    
if __name__ == "__main__":
    simulacion()