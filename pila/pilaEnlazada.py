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
        

class pilaEnlazada:
    __tope: nodo
    __cant: int
    
    def __init__(self):
        self.__tope= None
        self.__cant= 0
        
    def vacia(self):
        return self.__cant == 0
    
    def apilar(self, unElem): #insertar
        nuevo= nodo(unElem)
        nuevo.setSig(self.__tope)
        self.__tope= nuevo
        self.__cant += 1
    
    def desapilar(self): #suprimir
        if not self.vacia():
            unElem= self.__tope.getElem()
            self.__tope= self.__tope.getSig()
            self.__cant -= 1
            return unElem
        else:
            print("Pila vacía.")
            return None
        
    def verTope(self):
        if not self.vacia():
            return self.__tope.getElem()
        else:
            print("Pila vacía.")
            return None

    def recorrer (self):
        if not self.vacia():
            aux= self.__tope
            while aux != None:
                print(aux.getElem()) #imprime el dato
                aux= aux.getSig() #avanza
        else:
            print("Pila vacía.")