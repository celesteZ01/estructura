# la diferencia entre LE y LEO está en el metodo insertar y en la optimización de buscar. En LEO, el método insertar inserta los elementos en orden ascendente, mientras que en LE, los elementos se insertan en cualquier posición válida. Además, en LEO, el método buscar está optimizado para detener la búsqueda si encuentra un elemento mayor que el buscado, mientras que en LE, la búsqueda continúa hasta el final de la lista.
class nodo:
    __elem: int #dato
    __sig: object #enlace
    
    def __init__(self, elem: int):
        self.__elem= elem #asigna el número recibido al atributo privado del nodo
        self.__sig= None #inicializa la referencia al siguiente nodo en None (no apunta a nadie aún)
    
    #obtener/Leer → GET
    def getElem(self):  #devuelve el número guardado en el nodo
        return self.__elem
    
    def getSig(self): #devuelve el puntero al siguiente nodo
        return self.__sig
    
    #modificar/Asignar → SET
    def setElem(self, elem: int): #cambia el número guardado en el nodo 
        self.__elem = elem
        
    def setSig(self, sig: object): #hace que este nodo apunte a un nuevo nodo, retorna una referencia a otro objeto (El sig nodo o None)
        self.__sig = sig
        
# la flecha -> indica el tipo de dato que el método retorna (las saqué)
    
class ListaEnlazadaOrdenada:
    __cabeza: nodo
    __cant: int
    
    def __init__ (self): #este metodo ejecuta una acción pero no retorna nada
        self.__cabeza= None #inicializa la lista vacía, el puntero inicial no apunta a ningún nodo
        self.__cant= 0 #contador de nodos presentes en la estructura
        
    def vacia(self) -> bool: #retrna True si cant es 0, o False si en caso contrario
        return self.__cant == 0
    
    def insertarOrdenado (self, elem: int):
        nuevo= nodo(elem) #crea una caja nueva en memoria con el elemento y su puntero en None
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
        
    def suprimirPorContenido(self, elem: int):
        if self.vacia():
            print("Lista vacía.")
            return None

        ant = None
        act = self.__cabeza

        # Búsqueda con corte por orden
        while act is not None and act.getElem() < elem:
            ant = act
            act = act.getSig()

        # Si lo encontramos
        if act is not None and act.getElem() == elem:
            dato = act.getElem()
            if ant is not None:
                ant.setSig(act.getSig())  # Saltea el nodo intermedio/final
            else:
                self.__cabeza = act.getSig()  # Era la cabeza
            self.__cant -= 1
            return dato
        else:
            print("Elemento no encontrado.")
            return None
        
    def recuperar (self, pos: int):
        if 0 <= pos < self.__cant:
            aux= self.__cabeza
            for i in range(pos):
                aux= aux.getSig()
            return aux.getElem()
        else:
            print("Índice fuera de rango para recuperar.")
            return None
        
    def buscar (self, elem: int) -> bool:
        #busqueda lineal optimizada: corta si encuentra un elemento mayor, sino sigue buscando hasta el final. Retorna True si encuentra el elemento, False si no lo encuentra
        aux= self.__cabeza
        while aux is not None and aux.getElem() < elem:
            aux= aux.getSig()
        if aux is not None and aux.getElem() == elem:
            return True
        return False
    
    def recorrer (self):
        if self.vacia():
            print("Lista vacía.")
            return None
        aux= self.__cabeza
        while aux is not None:
            print(aux.getElem())
            aux= aux.getSig()
    
    def primerElem(self):
        if not self.vacia():
            return self.__cabeza.getElem()
        print("Lista vacía.")
        return None
    
    def ultimoElem(self):
        if not self.vacia():
            aux= self.__cabeza
            while aux.getSig() is not None:
                aux= aux.getSig()
            return aux.getElem()
        print("Lista vacía.")
        return None
    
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
    

if __name__ == "__main__":
    LEO = ListaEnlazadaOrdenada()

    # Insertamos datos desordenados
    LEO.insertarOrdenado(30)
    LEO.insertarOrdenado(10)
    LEO.insertarOrdenado(50)
    LEO.insertarOrdenado(20)

    print("--- Contenido ordenado automáticamente ---")
    LEO.recorrer()  # Imprime: 10, 20, 30, 50

    print("\n--- Búsqueda ---")
    print("¿Está el 20?:", LEO.buscar(20))  # True
    print("¿Está el 25?:", LEO.buscar(25))  # False (corta al llegar a 30)

    print("\n--- Suprimir posición 1 (el 20) ---")
    LEO.suprimir(1)
    LEO.recorrer()  # Imprime: 10, 30, 50