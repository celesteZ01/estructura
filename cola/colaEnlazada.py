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
        
        
class colaEnlazada:
    __inicio: nodo
    __fin: nodo
    __cant: int
    
    def __init__(self):
        self.__inicio= None
        self.__fin= None
        self.__cant= 0
        
    def vacia(self):
        return self.__cant == 0
    
    def encolar(self, unElem): #insertar
        nuevo= nodo(unElem)
        if self.vacia():
            self.__inicio= nuevo
        else:
            self.__fin.setSig(nuevo)
        self.__fin= nuevo
        self.__cant += 1
        
    def desencolar(self):
        if not self.vacia():
            unElem= self.__inicio.getElem()
            self.__inicio= self.__inicio.getSig()
            self.__cant -= 1
            if self.__inicio == None: #si sacamos el único que había
                self.__fin=None
            return unElem
        else:
            print("Cola vacía.")
            return None
        
    def recorrer(self):
        if not self.vacia():
            aux= self.__inicio
            while aux != None:
                print(aux.getElem())
                aux= aux.getSig()
        else:
            print("Cola vacía")