#Ejercicio2: Contruya un algoritmo que, haciendo uso de un Tad adecuado, permita simular durante 5 horas, el
#comportamineto de inscripciones de viviendas en el IPV, teniendo en cuenta que el tiempo de atencion del empleado
#es de 15 minutos en promedio. Ademas la frecuenia de llegada de solicitantes es de 10minutos.
#Una vez finalizada la simulacion, indique cual fue el tiempo maximo de cola de espera de aquellos solicitantes que no fueron atendidos.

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
    __inicio:nodo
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
        
def simulacion(min):
    cola= colaEnlazada()
    em=0
    t=1
    while t <= min:
        if (t % 10) == 0:
            cola.insertar(t)
            
        if em > 0:
            em -= 1
            
        if em == 0 and not cola.vacia():
            cola.suprimir()
            em= 15    
        t+=1  
    
    #si solo pide el que mas esperó, obviamente es el primero en la fila 
    if not cola.vacia():
        min_llegada= cola.suprimir() #se crea una variable y se le asigna el valor de lo que se va a suprimir? tipo lo que hay en elem
        max_esp= min - min_llegada # se crea otra variable para hacer la resta, si el tiempo es de 300 y la pers llegó en el 120... 300 - 120=180 min esperando... es un ejem
    else: 
        max_esp=0  
    
    #Recorrer toda la cola y ver quien esperó más pero es al pedo porque cola es por orden de llegada.
    # while not cola.vacia():
    #     min_llegada=cola.suprimir()
    #     te= min - min_llegada
    #     if te > max_esp:
    #         max_esp= te
    
    print("Fin de la simulación.")
    print(f"tiempo max en fila de espera: {max_esp} ") 


if __name__ == "__main__":
    m=300 # 5 horas
    simulacion(m)