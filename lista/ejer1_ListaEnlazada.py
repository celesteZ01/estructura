class nodo:
    __elem: int
    __sig: None
    
    def __init__(self, elem:int):
        self.__elem= elem
        self.__sig= None
        
    def getElem(self):
        return self.__elem
    
    def getSig(self):
        return self.__sig
    
    def setElem(self, elem):
        self.__elem  = elem
    
    def setSig(self, sig: object):
        self.__sig= sig


class ListaEncadenada: #lista enlazada
    __cabeza: nodo
    __cant: int
    
    def __init__(self):
        self.__cabeza= None
        self.__cant= 0
        
    def vacia(self):
        return self.__cant== 0
    
    def insertar (self, elem: int):
        nuevo= nodo(elem)
        nuevo.setSig(self.__cabeza)
        self.__cabeza= nuevo
        self.__cant += 1
    
    def insertarPorPosicion(self, pos: int, elem: int):
        if 0 <= pos <= self.__cant:
            nuevo = nodo(elem)
            if pos == 0:
                nuevo.setSig(self.__cabeza)
                self.__cabeza = nuevo
            else:
                anterior = self.__cabeza
                for _ in range(pos - 1):
                    anterior = anterior.getSig()
                nuevo.setSig(anterior.getSig())
                anterior.setSig(nuevo)
            self.__cant += 1
        else:
            print("Posición fuera de rango.")
                
    # def insertarOrdenado(self, elem):
    #     nuevo= nodo(elem)
    #     if self.__cabeza is None or elem < self.__cabeza.dato:
    #         nuevo.setSig(self.__cabeza)
    #         self.__cabeza= nuevo
    #     else:
    #         anterior= self.__cabeza
    #         while anterior.getSig() is not None and anterior.getSig().dato < elem:
    #             anterior= anterior.getSig()
    #         nuevo.setSig(anterior.getSig())
    #         anterior.setSig(nuevo)
    #     self.__cant += 1
        
    # def suprimir (self, pos: int):
    #     if 0 <= pos < self.__cant:
    #         if not self.vacia():
    #             anterior= None
    #             actual= self.__cabeza
    #             for i in range(pos):
    #                 anterior= actual
    #                 actual= anterior.getSig()
    #             if anterior:
    #                 anterior.setSig (actual.getSig())
    #             else:
    #                 self.__cabeza= actual.getSig()
    #             self.__cant -=1
    #         else:
    #             print("Lista vacía. mo se puede suprimir")
    #     else:
    #         print("Indice fuera de rango para suprimir")
            
    def suprimir(self, pos: int):
        if self.vacia():
            print("Lista vacía. No se puede suprimir.")
            return None

        if 0 <= pos < self.__cant:
            anterior = None
            actual = self.__cabeza
            for _ in range(pos):
                anterior = actual
                actual = actual.getSig()

            dato_eliminado = actual.getElem()

            if anterior is not None:
                anterior.setSig(actual.getSig())
            else:
                self.__cabeza = actual.getSig()

            self.__cant -= 1
            return dato_eliminado
        else:
            print("Índice fuera de rango para suprimir.")
            return None        
    
    def recorrer(self):
        aux= self.__cabeza
        while aux != None:
            print(aux.getElem())
            aux= aux.getSig()
    
    def buscar(self, elem):
        encontrado= False
        aux= self.__cabeza
        while aux != None and aux.getElem() != elem:
            aux= aux.getSig()
        if aux:
            encontrado= True
        return encontrado
    
    def recuperar(self, pos: int):
        if 0 <= pos <self.__cant:
            aux= self.__cabeza
            for i in range(pos):
                aux= aux.getSig()
            return aux.getElem()
        else:
            print("Posición fuera de rango")
            return None
        
    def primerElemento(self):
        if not self.vacia():
            return self.__cabeza.getElem()
        print("Lista vacía. No hay primer elemento.")
        return None
    
    def ultimoElemento(self):
        if not self.vacia():
            aux= self.__cabeza
            while aux.getSig() != None:
                aux= aux.getSig()
            return aux.getElem()
        print("Lista vacía. No hay último elemento.")
        return None
    
    def siguiente(self, pos: int):
        if 0 <= pos < self.__cant - 1:
            return pos + 1
        print("No hay posición siguiente.")
        return None

    def anterior(self, pos: int):
        if 0 < pos < self.__cant:
            return pos - 1
        print("No hay posición anterior.")
        return None
    
    
    
print("Lista Encadenada")
LE= ListaEncadenada()

LE.insertar(1)
LE.insertar(2)
LE.insertar(3)
LE.insertar(4)
LE.insertar(5)
LE.insertar(6)
LE.recorrer()
LE.suprimir(0)
print("Luego de suprimir")
LE.recorrer()
print(LE.buscar(6))       