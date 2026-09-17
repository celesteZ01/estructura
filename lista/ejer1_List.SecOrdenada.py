import numpy as np
class ListaSecuencialOrdenada:
    __cantidad: int
    __maximo: int
    __arreglo: np.ndarray
    
    def __init__ (self, max: int):
        self.__cantidad= 0
        self.__maximo= max
        self.__arreglo= np.array([None]*max, dtype=object)
        
    def vacia (self):
        return self.__cantidad== 0
    
    def llena (self):
        return self.__cantidad == self.__maximo
    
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
        
    def recuperar (self, pos: int):
        if 0 <= pos < self.__cantidad: #cuando se pone 0 <= pos < self.__cantidad y cuando 0 <= pos <= self.__cantidad
            return self.__arreglo[pos]
        print("Posición fuera de rango")
        return None
    
    def buscar (self, elem: int):
        #busqueda secuencial optimizada: corta si encuentra un elemnto mayor, sino sigue buscando hasta el final. Retorna el indice donde se encuentra el elemento, si no lo encuentra retorna -1
        i=0
        while i < self.__cantidad and self.__arreglo[i] < elem:
            i += 1
        if i < self.__cantidad and self.__arreglo[i] == elem:
            return i
        return -1
    
    #otra forma de busqueda... busqueda binaria
    def buscar_elemento(self, elemB: int):
        izq = 0
        der = self.__cant - 1

        while izq <= der:
            medio = (izq + der) // 2
            if self.__arreglo[medio] == elemB:
                return medio
            elif self.__arreglo[medio] < elemB:
                izq = medio + 1
            else:
                der = medio - 1

        return -1
    
    def recorrer (self):
        if self.vacia():
            print("Lista vacía.")
        else:
            for i in range (self.__cantidad):
                print(f"Elemento en posición {i}: {self.__arreglo[i]}")
                
    def primerElemento (self):
        if not self.vacia():
            return self.__arreglo[0]
        return None
    
    def ultimoElemento(self):
        if not self.vacia():
            return self.__arreglo[self.__cantidad-1] #porque self.__cantidad-1 y no self.__cantidad? porque self.__cantidad es la cantidad de elementos, y el último elemento está en la posición self.__cantidad-1, ya que los índices empiezan en 0.
        return None
    
    def siguiente (self, pos: int):
        if 0 <= pos <self.__cantidad - 1:
            return pos + 1
        return None
    
    def anterior (self, pos: int):
        if 0 < pos < self.__cantidad:
            return pos -1
        return None
    
# Claro, te explico los comentarios y preguntas que hiciste en el código:
# 1. En el método `insertarOrdenado`, preguntaste por qué se usa `return` después de imprimir "Lista llena". La razón es que si la lista está llena, no se puede insertar un nuevo elemento, por lo que se termina la ejecución del método y se sale de él. Si no pusieras `return`, el código seguiría ejecutándose y podría causar errores al intentar insertar en una lista llena.
# 2. En el método `suprimir`, preguntaste por la diferencia entre `return` y `return None`. En Python, `return` sin ningún valor explícito devuelve `None` por defecto. Por lo tanto, `return` y `return None` son equivalentes en este contexto. La elección entre uno u otro es más una cuestión de estilo y claridad del código.
# 3. En el método `recuperar`, preguntaste cuándo usar `0 <= pos < self.__cantidad` y cuándo usar `0 <= pos <= self.__cantidad`. La condición `0 <= pos < self.__cantidad` se usa para asegurarse de que la posición `pos` esté dentro del rango válido de índices de la lista. Dado que los índices comienzan en 0 y van hasta `self.__cantidad - 1`, esta condición es correcta. Usar `0 <= pos <= self.__cantidad` permitiría que `pos` sea igual a `self.__cantidad`, lo cual sería un índice fuera de rango, ya que no hay un elemento en esa posición.      