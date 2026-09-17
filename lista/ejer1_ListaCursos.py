import numpy as np

class nodoCursor:
    __dato: int
    __sig: int
        
    def __init__ (self):
        self.__dato= None
        self.__sig= -1  #representa None, fin de la lista
        
    #getters y setters para respetar el encapsulamiento.
    def getDato(self):
        return self.__dato
    
    def getSig(self):
        return self.__sig
    
    def setDato(self, dato): #de cualquier tipo
        self.__dato= dato
        
    def setSig(self, sig: int): #si o si int
        self.__sig= sig
        
class ListaCursor:
    __max: int
    __cant: int
    __cabeza: int
    __disponible: int
    __espacio: np.ndarray
    
    def __init__(self, max: int):
        self.__max= max
        self.__cant= 0
        self.__cabeza= -1 #no hay datos aún
        self.__disponible= 0 #el primer lugar libre es el cero.
        self.__espacio= np.empty(self.__max, dtype=object)
        
        #llenar el arreglo con los nodos.
        for i in range(self.__max):
            self.__espacio[i]= nodoCursor()
            
        #enlazar los casilleros libres: 0 -> 1 -> 2 ... -> -1
        for i in range(self.__max -1):
            self.__espacio[i].setSig(i+1)
        self.__espacio[self.__max -1].setSig(-1)
        
    def vacia(self):
        return self.__cant == 0
    
    def llena (self):
        return self.__disponible == -1
    
    # Métodos privados auxiliares para pedir y liberar "memoria"
    def __obtenerEspacio(self):
        """Equivale a crear un nodo en RAM: toma el primer casillero libre."""
        if self.llena():
            return -1
        cursor = self.__disponible
        self.__disponible = self.__espacio[cursor].getSig()
        return cursor
    
    def __liberarEspacio(self, cursor: int):
        """Equivale a borrar un nodo: devuelve el casillero al pozo de libres."""
        self.__espacio[cursor].setDato(None)
        self.__espacio[cursor].setSig(self.__disponible)
        self.__disponible = cursor
        
    def insertar(self, elem):
        """Inserta siempre al frente (en la cabeza)."""
        nuevo = self.__obtenerEspacio()
        if nuevo == -1:
            print("Lista llena. No hay espacio en memoria de cursores.")
            return

        self.__espacio[nuevo].setDato(elem)
        self.__espacio[nuevo].setSig(self.__cabeza)
        self.__cabeza = nuevo
        self.__cant += 1

    def insertarPorPosicion(self, pos: int, elem):
        """Inserta en una posición determinada."""
        if not (0 <= pos <= self.__cant):
            print("Posición fuera de rango.")
            return

        nuevo = self.__obtenerEspacio()
        if nuevo == -1:
            print("Lista llena. No hay espacio.")
            return

        self.__espacio[nuevo].setDato(elem)

        if pos == 0:
            self.__espacio[nuevo].setSig(self.__cabeza)
            self.__cabeza = nuevo
        else:
            anterior = self.__cabeza
            for _ in range(pos - 1):
                anterior = self.__espacio[anterior].getSig()

            self.__espacio[nuevo].setSig(self.__espacio[anterior].getSig())
            self.__espacio[anterior].setSig(nuevo)

        self.__cant += 1
        
    def suprimir(self, pos: int):
        if self.vacia():
            print("Lista vacía. No se puede suprimir.")
            return None

        if not (0 <= pos < self.__cant):
            print("Índice fuera de rango para suprimir.")
            return None

        anterior = -1
        actual = self.__cabeza

        for _ in range(pos):
            anterior = actual
            actual = self.__espacio[actual].getSig()

        eliminado = self.__espacio[actual].getDato()

        if anterior != -1:
            # Saltea el nodo actual conectando anterior con el siguiente de actual
            self.__espacio[anterior].setSig(
                self.__espacio[actual].getSig()
            )
        else:
            # Si se elimina la cabeza, la cabeza pasa a ser la siguiente
            self.__cabeza = self.__espacio[actual].getSig()

        self.__liberarEspacio(actual)
        self.__cant -= 1
        return eliminado
    
    def recuperar(self, pos: int):
        if 0 <= pos < self.__cant:
            cursor = self.__cabeza
            for _ in range(pos):
                cursor = self.__espacio[cursor].getSig()
            return self.__espacio[cursor].getDato()
        print("Posición fuera de rango.")
        return None

    def buscar(self, elem):
        cursor = self.__cabeza
        while cursor != -1 and self.__espacio[cursor].getDato() != elem:
            cursor = self.__espacio[cursor].getSig()
        return cursor != -1

    def recorrer(self):
        if self.vacia():
            print("Lista vacía.")
            return

        cursor = self.__cabeza
        while cursor != -1:
            print(self.__espacio[cursor].getDato())
            cursor = self.__espacio[cursor].getSig()
            
    def primerElemento(self):
        if not self.vacia():
            return self.__espacio[self.__cabeza].getDato()
        return None

    def ultimoElemento(self):
        if not self.vacia():
            cursor = self.__cabeza
            while self.__espacio[cursor].getSig() != -1:
                cursor = self.__espacio[cursor].getSig()
            return self.__espacio[cursor].getDato()
        return None

    def siguiente(self, pos: int):
        if 0 <= pos < self.__cant - 1:
            return pos + 1
        return None

    def anterior(self, pos: int):
        if 0 < pos < self.__cant:
            return pos - 1
        return None
    
if __name__ == "__main__":
    lista = ListaCursor(max=4)

    print("--- 1. Insertando elementos al frente ---")
    lista.insertar(10)
    lista.insertar(20)
    lista.insertar(30)
    lista.recorrer()  # Imprime: 30, 20, 10

    print("\n--- 2. Insertar por posición (el 99 en pos 1) ---")
    lista.insertarPorPosicion(1, 99)
    lista.recorrer()  # Imprime: 30, 99, 20, 10

    print("\n--- 3. Suprimir la cabeza (posición 0) ---")
    print("Elemento eliminado:", lista.suprimir(0))  # 30
    lista.recorrer()  # Imprime: 99, 20, 10

    print("\n--- 4. Comprobaciones ---")
    print("¿Está el 20?:", lista.buscar(20))  # True
    print("Primer elemento actual:", lista.primerElemento())  # 99
    print("Último elemento actual:", lista.ultimoElemento())  # 10    