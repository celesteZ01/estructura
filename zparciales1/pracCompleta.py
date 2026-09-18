#PILA SECUENCIAL
import numpy as np
class pilaSecuencial:
    __cant: int #cantidad de elementos cargados, índice
    __dimension: int
    __arreglo: np.ndarray
    
    def __init__ (self, dim=10):
        self.__cant= 0 
        self.__dimension= dim
        self.__arreglo= np.empty(dim, dtype=object)
    
    def vacia(self):
        return self.__cant == 0
    
    def llena(self):
        return self.__cant == self.__dimension
    
    def insertar(self, elem):
        if self.__cant < self.__dimension:
            self.__arreglo[self.__cant]= elem
            self.__cant += 1
        else:
            print("Pila llena.")
            
    def suprimir (self):
        if self.__cant > 0:
            self.__cant -=1
            return self.__arreglo[self.__cant]
        else:
            print("Pila vacía.")
            return None
        
    def recorrer (self):
        for i in range(self.__cant -1, -1, -1):
            print(self.__arreglo[i])
            
#PILA ENLAZADA
class nodo:
    __elem:object
    __sig: object
    
    def __init__(self, elem):
        self.__elem= elem
        self.__sig= None
        
    def getElem(self):
        return self.__elem
    def getSig(self):
        return self.__sig
    def setElem(self, elem):
        self.__elem = elem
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
    
    def insertar(self, elem):
        nuevo=nodo(elem)
        nuevo.setSig(self.__tope)
        self.__tope= nuevo
        self.__cant += 1
    
    def suprimir (self):
        if not self.vacia():
            unElem=self.__tope.getElem()
            self.__tope= self.__tope.getSig()
            self.__cant -= 1
            return unElem
        else:
            print("pila vacía, no hay nada para suprimir")
            return None
    
    def recorrer(self):
        if not self.vacia():
            aux= self.__tope
            while aux != None:
                print (aux.getElem())
                aux=aux.getElem()
        else:
            print("Pila vacía.")
            
#COLA SECUENCIAL
import numpy as np
class colaSecuencial:
    __inicio: int
    __final: int
    __cant: int
    __dim: int
    __arreglo: np.ndarray
    
    def __init__(self, dim=10):
        self.__inicio= 0
        self.__final= 0
        self.__cant= 0
        self.__dim= dim
        self.__arreglo= np.empty(dim, dtype=object)
        
    def vacia(self):
        return self.__cant == 0
    
    def llena(self):
        return self.__cant == self.__dim
    
    def insertar(self, elem):
        if self.__cant < self.__dim:
            self.__arreglo[self.__final]= elem
            self.__final=(self.__final + 1) % self.__dim #mueve el índice que marca en qué casillero del arreglo vas a guardar el próximo dato.
            self.__cant += 1
        else:
            print("Cola llena.")
            
    def suprimir(self):
        if not self.vacia():
            unElem= self.__arreglo[self.__inicio]
            self.__inicio= (self.__inicio +1 ) % self.__dim
            self.__cant -= 1
            return unElem
        else:
            print("Cola vacía.")
            return None
        
    def recorrer(self):
        if not self.vacia():
            recorrido= self.__inicio
            for i in range(self.__cant):
                print (self.__arreglo[i])
                i= (i + 1) % self.__dim
                
#COLA ENCADENADA/ENLAZADA
class nodo:
    __elem: object
    __sig: object
    
    def __init__(self, elem):
        self.__elem= elem
        self.__sig=None
    
    def getElem(self):
        return self.__elem
    def getSig(self):
        return self.__sig
    def setElem(self, elem):
        self.__elem = elem
    def setSig(self, sig):
        self.__sig= sig
        
class colaEnlazada:
    __inicio: nodo
    __final: nodo
    __cant: int
    
    def __init__(self):
        self.__inicio= None
        self.__final= None
        self.__cant= 0
        
    def vacia(self):
        return self.__ == 0
    
    def insertar(self, elem):
        nuevo=nodo(elem)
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
            if self.__inicio == None:
                self.__final= None
            return unElem
        else:
            print("Cola vacía")
            return None 
        
    def recorrer (self):
        if not self.vacia():
            aux= self.__inicio
            for i in range(self.__cant):
                print(aux.getElem())
                aux= aux.getSig()
        else:
            print("Cola vacía")
            
#LISTA SECUENCIAL
import numpy as np
class listaSecuencial:
    __cant: int
    __max: int
    __arreglo: np.ndarray
    
    def __init__(self, max:int):
        self.__cant= 0
        self.__max= max
        self.__arreglo= np.empty(max, dtype=object)
    
    def vacia(self):
        return self.__cant == 0
    
    def llena(self):
        return self.__cant == self.__max

    def insertar(self, elem):
        if not self.llena():
            self.__arreglo[self.__cant]=elem
            self.__cant += 1
        else:
            print("Lista vacía")
            
    def suprimir(self, pos: int):
        if self.vacia():
            print("Lista vacía")
            return None
        if 0 <= pos < self.__cant:
            eliminado= self.__arreglo[pos]
            for i in range(pos, self.__cant -1):
                self.__arreglo[i]=self.__arreglo[i+1]
            self.__cant -= 1
            self.__arreglo[self.__cant]=None #limpia la última celda
            return eliminado
        else:
            print("índice fuera de rango para suprimir.")
            
    def insertarporPosicion(self, elem, pos:int):
        if not self.llena():
            if 0 <= pos <= self.__cant:
                for i in range(self.__cant, pos, -1):
                    self.__arreglo[i]= self.__arreglo[i-1]
                self.__arreglo[pos]= elem
                self.__cant += 1
            else:
                print("Posición fuera de rango.")
        else:
            print("Lista llena.")
            
    def buscar(self, elem):
        i= 0
        while i < self.__cant and self.__arreglo[i] != elem:
            i += 1
        if i < self.__cant and self.__arreglo[i] == elem:
            return i
        else:
            return -1
        
    def siguiente(self, pos:int):
        if 0 <= pos < self.__cant -1:
            return pos + 1
        print ("No hay elemento siguiente.")
        return None

    def anterior(self, pos: int):
        if 0 < pos < self.__cant:
            return pos - 1
        print("No hay elemento anterior")
        return None
    
#LISTA SECUENCIAL ORDENADA
import numpy as np
class listaSecOrdenada:
    __cant: int
    __max: int
    __arreglo: np.ndarray
    
    def __init__(self, max: int):
        self.__cant= 0
        self.__max= max
        self.__arreglo= np.array([None]*max, dtype=object)
    
    def vacia(self):
        return self.__cant == 0
    
    def llena(self):
        return self.__cant == self.__max
    
    def insertarOrdenado (self, elem: int):
        #inserta el elemento manteniendo el otrden ascendente.
        if self.llena():
            print("Lista llena")
        else:
            #1. buscar la posición donde se debe insertar el elemento
            pos=0
            while pos < self.__cantidad and self.__arreglo[pos] < elem:
                pos += 1
            #2. desplazar hacia la derecha para hacer el lugar
            for i in range (self.__cantidad, pos, -1):
                self.__arreglo[i]= self.__arreglo[i-1]
            #3. insertar el elemento en la posición encontrada e incrementar la cantidad
            self.__arreglo[pos]= elem
            self.__cantidad += 1     
    
    def suprimir (self, pos: int):
        if self.vacia():
            print("Lista vacía. No se puede suprimir.")
            return None #que diferencia hay entre poner return y poner return None?
        
        if 0 <= pos < self.__cantidad:
            eliminado= self.__arreglo[pos]
            for i in range (pos, self.__cantidad -1):
                self.__arreglo[i]= self.__arreglo[i+1]
                
            self.__cantidad -= 1
            self.__arreglo[self.__cantidad]= None #limpiamos la última celda
            return eliminado
        else:
            print("Índice fuera de rango para suprimir.")
            return None  
    
    def buscarBin(self, elem):
        izq= 0
        der= 0
        while izq <= der:
            medio= (izq + der) // 2
            if self.__arreglo[medio] == elem:
                return medio
            elif self.__arreglo[medio] < elem:
                izq= medio + 1
            else:
                der= medio - 1
                
    def siguiente (self, pos: int):
        if 0 <= pos <self.__cantidad - 1:
            return pos + 1
        return None
    
    def anterior (self, pos: int):
        if 0 < pos < self.__cantidad:
            return pos -1
        return None
        
#LISTA ENLAZADA
class nodo:
    __elem:object
    __sig: object
    
    def __init__(self, elem):
        self.__elem= elem
        self.__sig= None
        
    def getElem(self):
        return self.__elem
    def getSig(self):
        return self.__sig
    def setElem(self, elem):
        self.__elem = elem
    def setSig(self, sig):
        self.__sig= sig
        
class listaEnlazada():
    __cabeza: nodo
    __cant: int
    
    def __init__(self):
        self.__cabeza= None
        self.__cant= 0
        
    def vacia(self):
        return self.__cant == 0
    
    def insertar(self, elem):
        nuevo= nodo(elem)
        nuevo.setSig(self.__cabeza)
        self.__cabeza=nuevo
        self.__cant += 1
    
    def suprimir(self, pos: int):
        if self.vacia():
            print("Lista vacía, no hay nada que suprimir")
        
        if 0 <= pos < self.__cant:
            anterior= None
            actual= self.__cabeza
            for i in range(pos):
                anterior= actual
                actual=actual.getSig()
            dato_eliminado= actual.getElem()
            if anterior is not None:
                anterior.setSig(actual.getSig())
            else:
                self.__cabeza= actual.getSig()
            self.__cant -= 1
            return dato_eliminado
        else:
            print("indice fuera de rango")
            return None
        
    def buscar(self, elem):
        encontrado= False
        aux= self.__cabeza
        while aux != None and aux.getElem() != elem:
            aux= aux.getSig()
        if aux:
            encontrado= True
        return encontrado
    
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
        
#LISTA ENLAZADA ORDENADA
class nodo:
    __elem:object
    __sig: object
    
    def __init__(self, elem):
        self.__elem= elem
        self.__sig= None
        
    def getElem(self):
        return self.__elem
    def getSig(self):
        return self.__sig
    def setElem(self, elem):
        self.__elem = elem
    def setSig(self, sig):
        self.__sig= sig
        
class listaEnlazadaOrdenada:
    __cabeza: nodo
    __cant: int
        
    def __init__(self):
        self.__cabeza= None
        self.__cant= 0
            
    def vacia(self):
        return self.__cant == 0
    
    def insertarOrdenado(self, elem):
        nuevo= nodo(elem)
        #caso1: lista vacía o elem menor que el primer elemento (la cabeza)
        if self.__cabeza is None or elem < self.__cabeza.getElem():
            nuevo.setSig(self.__cabeza)
            self.__cabeza= nuevo
        else:
            #caso2: buscar el nodo previo al punto de inserción (o sea, el nodo cuyo siguiente es mayor que elem o None)
            anterior= self.__cabeza
            while (
                anterior.getSig() is not None and 
                anterior.getSig().getElem() < elem):
                anterior= anterior.getSig()
            #enlazar el nuevo nodo en su posición
            nuevo.setSig(anterior.getSig())
            anterior.setSig(nuevo)
        self.__cant += 1    
        
    def suprimir (self, pos: int):
        if self.vacia():
            print("Lista vacía. No se puede suprimir.")
            return None
        
        if 0 <= pos < self.__cant:
            anterior= None
            actual= self.__cabeza
            for i in range(pos):
                anterior= actual
                actual= actual.getSig()
            datoEliminado= actual.getElem()
            
            if anterior is not None:
                anterior.setSig(actual.getSig())
            else:
                self.__cabeza= actual.getSig()
            self.__cant -= 1
            return datoEliminado
        else:
            print("Índice fuera de rango para suprimir.")
            return None
        
    def buscar (self, elem: int) -> bool:
        #busqueda lineal optimizada: corta si encuentra un elemento mayor, sino sigue buscando hasta el final. Retorna True si encuentra el elemento, False si no lo encuentra
        aux= self.__cabeza
        while aux is not None and aux.getElem() < elem:
            aux= aux.getSig()
        if aux is not None and aux.getElem() == elem:
            return True
        return False
    
    def elemento_anterior(self, elem: int):
        actual= self.__cabeza
        anterior= None
        #corta si se termina la lista o si el elem actual ya es mayor al buscado.
        while actual is not None and actual.getElem() < elem:
            anterior=actual
            actual=actual.getSig()
        
        #verificar si realmente fue encontrado
        if actual is not None and actual.getElem() == elem:
            if anterior is not None:
                return anterior.getElem() #tiene un elemento atrás: devuelve su valor
            else:
                return None #era el primero de la lista, no tiene anterior
        else:
            return None #no estaba en la lista
        
    def elemento_siguiente(self, elem: int):
        actual = self.__cabeza

        # Avanza mientras haya nodos y sean menores al buscado
        while actual is not None and actual.getElem() < elem:
            actual = actual.getSig()

        # Si lo encontramos en la lista
        if actual is not None and actual.getElem() == elem:
            sig_nodo = actual.getSig()
            if sig_nodo is not None:
                return (
                    sig_nodo.getElem()
                )  # Retorna el valor del que está adelante
            else:
                return None  # Era el último nodo de la lista
        else:
            return None  # El elemento ni siquiera estaba en la lista