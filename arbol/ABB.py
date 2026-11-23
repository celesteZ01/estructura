#ABB árbol binario de búsqueda
class nodo:
    __valor: int
    __izq: object
    __der: object
    
    def __init__(self, val):
        self.__valor= val
        self.__izq= None
        self.__der= None
        
    def getValor(self):
        return self.__valor
    
    def getIzq(self):
        return self.__izq
    
    def getDer(self):
        return self.__der
    
    def setValor(self, nuevo):
        self.__valor= nuevo
        
    def setIzq(self, nuevoIzq: object):
        self.__izq= nuevoIzq
        
    def setDer(self, nuevoDer: object):
        self.__der= nuevoDer
        
class arbol:
    __raiz: nodo
    
    def __init__(self):
        self.__raiz= None
        
    def vacio(self):
        return self.__raiz is None
# -------------------- INSERTAR --------------------    
    def insertar(self, valor): #método público → evaluar si el árbol está vacío para asiganr directamente la raíz o llamar al método recursivo 
        if not self.__raiz:
            self.__raiz= nodo(valor)
        else:
            self.__insertarRec(self.__raiz, valor)
            
    def __insertarRec(self, nodoAct: nodo, valor): #privado
        if valor == nodoAct.getValor():
            print(f"Error: la clave {valor} ya existe ne el arbol")
        elif valor < nodoAct.getValor(): # si el valor es menor que el nodo actual (la raíz), se inserta a la izquierda
            if nodoAct.getIzq() is None:
                nodoAct.setIzq(nodo(valor))
            else:
                self.__insertarRec(nodoAct.getIzq(), valor)
        else:
            if nodoAct.getDer() is None:
                nodoAct.setDer(nodo(valor))
            else:
                self.__insertarRec(nodoAct.getDer(), valor)
                
# -------------------- SUPRIMIR --------------------
    def suprimir(self, valor): #público
        self.__raiz= self.__suprimirRec(self.__raiz, valor)
    
    def __suprimirRec(self, nodoAct: nodo, valor): #privado
        if nodoAct is None:
            print(f"Error: El elemento {valor} no existe")
            return None
        
        if valor < nodoAct.getValor(): #si el valor es menor que el nodo actual, se busca en el subárbol izquierdo
            nodoAct.setIzq(self.__suprimirRec(nodoAct.getIzq(), valor))
        elif valor > nodoAct.getValor(): #si el valor es mayor que el nodo actual, se busca en el subárbol derecho
            nodoAct.setDer(self.__suprimirRec(nodoAct.getDer(), valor))
        else:#encontró el nodo a eliminar
            #caso1: Hoja sin hijos
            if nodoAct.getIzq() is None and nodoAct.getDer() is None:
                return None
            #caso2: Nodo con un solo hijo
            elif nodoAct.getIzq() is None:
                return nodoAct.getDer()
            elif nodoAct.getDer() is None:
                return nodoAct.getIzq()
            #caso3: Nodo con dos hijos (reemplaza por el mayor del subárbol izquierdo o el menor del subárbol derecho)
            else: 
                maxIzq= self.__buscarMax(nodoAct.getIzq())
                nodoAct.setValor(maxIzq)
                nodoAct.setIzq(self.__suprimirRec(nodoAct.getIzq(), maxIzq))
        return nodoAct
    
    def __buscarMax(self, nodoAct: nodo):
        while nodoAct.getDer() is not None: #mientras haya un hijo derecho, se sigue buscando
            nodoAct= nodoAct.getDer() #actualiza el nodo a su hijo derecho
        return nodoAct.getValor() #devuelve el valor del nodo más grande (el que no tiene hijo derecho)


# -------------------- BUSCAR --------------------                
    def buscar(self, valor): #público
        return self.__busquedaRec(self.__raiz, valor)
    
    def __busquedaRec(self, nodoAct: nodo, valor): #privado
        if nodoAct is None: #no hay raíz o llega al final y no estaba
            return False
        elif nodoAct.getValor() == valor: #lo encuentra
            return True
        elif valor < nodoAct.getValor(): 
            return self.__busquedaRec(nodoAct.getIzq(), valor) #el valor es menor que el nodo actual, busca en el subárbol izquierdo
        else:
            return self.__busquedaRec(nodoAct.getDer(), valor) #el valor es mayor que el nodo actual, busca en el subárbol derecho
        

# -------------------- NIVEL -------------------- 
    def nivel(self, valor): #público
        return self.__nivelRec(self.__raiz, valor, 1)
        
    def __nivelRec(self, nodoAct: nodo, valor, nivel):
        if nodoAct is None:
            print(f"Error: El elemento {valor} no existe")
            return -1 #no se econtró el valor (Código de error)
        elif nodoAct.getValor() == valor:
            return nivel
        elif valor < nodoAct.getValor():
            return self.__nivelRec(nodoAct.getIzq(), valor, nivel +1)
        else:
            return self.__nivelRec(nodoAct.getDer(), valor, nivel +1)


#-------------------- OBTENER NODO -------------------- importante para los métodos hoja, hijo y padre
    def __obtenerNodo(self, nodoAct: nodo, valor):
        if nodoAct is None or nodoAct.getValor() == valor:
            return nodoAct
        elif valor < nodoAct.getValor():
            return self.__obtenerNodo(nodoAct.getIzq(), valor)
        else:
            return self.__obtenerNodo(nodoAct.getDer(), valor)

# -------------------- HOJA -------------------- 
    def hoja(self, valor):  #evalua si el nodo no tiene descendientes directos (hijos)=es de grado 0
        nodoAct= self.__obtenerNodo(self.__raiz, valor)
        if nodoAct is not None:
            return nodoAct.getIzq() is None and nodoAct.getDer() is None
        else:
            print(f"Error: El nodo {valor} no existe")
            return False


# -------------------- HIJO -------------------- 
    def hijo(self, padre, hijo): #evalua si el nodo hijo desciende directamente del nodo padre
        nodoPadre= self.__obtenerNodo(self.__raiz, padre)
        if nodoPadre is None:
            print(f"Error: El padre {padre} no existe")
            return False
        es_hijo= False 
        if nodoPadre.getIzq() is not None and nodoPadre.getIzq().getValor() == hijo:
            es_hijo= True
        elif nodoPadre.getDer() is not None and nodoPadre.getDer().getValor() == hijo:
            es_hijo= True
        return es_hijo
        
    
# -------------------- PADRE -------------------- 
    def padre(self, padre, hijo): #evalua si el nodo padre directo del hijo
        #al sel la recíproca de hijo, podemos reutilizar el método hijo (evalua la misma relación de parentesco directo)
        return self.hijo(padre, hijo)
# -------------------- CAMINO -------------------- 
    def camino(self, valor):
        camino= []
        self.__caminoRec(self.__raiz, valor, camino)
        return camino

    def __caminoRec(self, nodoAct: nodo, valor, camino):
        if nodoAct is None:
            camino.clear() # si no existe, vacía la lista
            return False
        camino.append(nodoAct.getValor())
        if nodoAct.getValor() == valor:
            camino.append(nodoAct.getValor())
            return True
        elif valor < nodoAct.getValor():
            return self.__caminoRec(nodoAct.getIzq(), valor, camino)
        else:   
            return self.__caminoRec(nodoAct.getDer(), valor, camino)

# -------------------- ALTURA -------------------- 
    def altura(self): 
        return self.__alturaRec(self.__raiz)
    
    def __alturaRec(self, nodoAct: nodo):
        if nodoAct is None:
            return 0
        else:
            alturaIzq= self.__alturaRec(nodoAct.getIzq())
            alturaDer= self.__alturaRec(nodoAct.getDer())
            return 1 + max(alturaIzq, alturaDer)
    
# -------------------- IN ORDEN -------------------- 
    def inOrden(self):  #izq → raíz → der
        self.__inOrdenRec(self.__raiz)
        print() #para que haga un salto de línea al final
    
    def __inOrdenRec(self, nodoAct: nodo): #privado
        if nodoAct is not None:
            self.__inOrdenRec(nodoAct.getIzq())
            print(nodoAct.getValor(), end=" ") #lee la raíz
            self.__inOrdenRec(nodoAct.getDer())
# -------------------- PRE ORDEN -------------------- 
    def preOrden(self): #raíz → izq → der 
        self.__preOrdenRec(self.__raiz)
        print() #para que haga un salto de línea al final
    
    def __preOrdenRec(self, nodoAct: nodo): #privado
        if nodoAct is not None:
            print(nodoAct.getValor(), end=" ") #lee la raíz
            self.__preOrdenRec(nodoAct.getIzq())
            self.__preOrdenRec(nodoAct.getDer())
    
# -------------------- POST ORDEN -------------------- 
    def postOrden(self): #izq → der → raíz
        self.__postOrdenRec(self.__raiz)
        print() #para que haga un salto de línea al final

    def __postOrdenRec(self, nodoAct: nodo): #privado
        if nodoAct is not None:
            self.__postOrdenRec(nodoAct.getIzq())
            self.__postOrdenRec(nodoAct.getDer())
            print(nodoAct.getValor(), end=" ") #lee la raíz