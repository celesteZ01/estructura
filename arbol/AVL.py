#Árbol Balanceado (AVL) 
# /// es un tipo de árbol binario de búsqueda que mantiene su altura balanceada para garantizar un rendimiento eficiente en
# operaciones de inserción, eliminación y búsqueda. En un árbol AVL, la diferencia de altura entre los subárboles izquierdo
# y derecho de cualquier nodo no puede ser mayor que uno. Esto asegura que el árbol permanezca aproximadamente equilibrado, 
# lo que permite que las operaciones se realicen en tiempo logarítmico. ///

class nodo:
    __valor: int
    __izq: object
    __der: object
    __bal: int

    def __init__(self, val: int):
        self.__valor = val
        self.__izq = None
        self.__der = None
        self.__bal = 0  # Nace balanceado (0)

    def getValor(self):
        return self.__valor

    def getIzq(self):
        return self.__izq

    def getDer(self):
        return self.__der

    def getBal(self):
        return self.__bal

    def setValor(self, nuevo: int):
        self.__valor = nuevo

    def setIzq(self, nuevoIzq: object):
        self.__izq = nuevoIzq

    def setDer(self, nuevoDer: object):
        self.__der = nuevoDer

    def setBal(self, nuevoBal: int):
        self.__bal = nuevoBal


class arbol:
    __raiz: nodo

    def __init__(self):
        self.__raiz = None

    def vacio(self):
        return self.__raiz is None

    # -------------------- MÉTODOS AUXILIARES DE ALTURA Y BALANCE --------------------
    def altura(self):
        return self.__alturaRec(self.__raiz)

    def __alturaRec(self, nodoAct: nodo):
        if nodoAct is None:
            return 0
        else: 
            altIzq = self.__alturaRec(nodoAct.getIzq())
            altDer = self.__alturaRec(nodoAct.getDer())
            return 1 + max(altIzq, altDer)

    def __calcularBalance(self, nodoAct: nodo):
        if nodoAct is None:
            return 0
        else: 
        # Bal = Altura(Derecha) - Altura(Izquierda)
            return self.__alturaRec(nodoAct.getDer()) - self.__alturaRec(nodoAct.getIzq())

    def __actualizarBalance(self, nodoAct: nodo):
        if nodoAct is not None:
            nodoAct.setBal(self.__calcularBalance(nodoAct))

    # -------------------- ROTACIONES --------------------
    def __rotacionDerecha(self, nodoAct: nodo): #II
        nuevoNodo = nodoAct.getIzq()          # creamos una variable y le asignamos el nodo (valor y punteros) que está a la izquierda de nodoAct... get lee y devuelve lo que hay guardado en esa variable // tecnicamente sería como asignarle una etiqueta para identificar un nodo que ya existe
        nodoAct.setIzq(nuevoNodo.getDer())    # la raíz sobrescribe su puntero izquierdo con la dirección del nodo al que apunta el puntero derecho de nuevoNodo
        nuevoNodo.setDer(nodoAct)             # ahora nuevoNodo apunta a la raíz
        self.__actualizarBalance(nodoAct)
        self.__actualizarBalance(nuevoNodo)
        return nuevoNodo                      # Retorna la nueva raíz del subárbol

    def __rotacionIzquierda(self, nodoAct: nodo): #DD
        nuevoNodo = nodoAct.getDer()          
        nodoAct.setDer(nuevoNodo.getIzq())   
        nuevoNodo.setIzq(nodoAct)             
        self.__actualizarBalance(nodoAct)
        self.__actualizarBalance(nuevoNodo)
        return nuevoNodo                      

    def __rotacionDobleIzquierdaDerecha(self, nodoAct: nodo): #ID
        # 1. Rota a la izquierda sobre el hijo izquierdo
        nodoAct.setIzq(self.__rotacionIzquierda(nodoAct.getIzq()))
        # 2. Rota a la derecha sobre el nodo actual
        return self.__rotacionDerecha(nodoAct)

    def __rotacionDobleDerechaIzquierda(self, nodoAct: nodo): #DI
        # 1. Rota a la derecha sobre el hijo derecho
        nodoAct.setDer(self.__rotacionDerecha(nodoAct.getDer()))
        # 2. Rota a la izquierda sobre el nodo actual
        return self.__rotacionIzquierda(nodoAct)
    
    def __rebalancear(self, nodoAct: nodo):
        # 1. Primero actualizamos el balance del nodo actual
        self.__actualizarBalance(nodoAct)
        balance = nodoAct.getBal()

        # CASO A: El subárbol está pesado hacia la IZQUIERDA (bal <= -2)
        if balance < -1:
            # Preguntamos por el balance de su hijo izquierdo
            if nodoAct.getIzq().getBal() <= 0:
                # Línea recta continua: Izquierda - Izquierda (II)
                return self.__rotacionDerecha(nodoAct)
            else:
                # Codo o zigzag: Izquierda - Derecha (ID)
                return self.__rotacionDobleIzquierdaDerecha(nodoAct)

        # CASO B: El subárbol está pesado hacia la DERECHA (bal >= 2)
        if balance > 1:
            # Preguntamos por el balance de su hijo derecho
            if nodoAct.getDer().getBal() >= 0:
                # Línea recta continua: Derecha - Derecha (DD)
                return self.__rotacionIzquierda(nodoAct)
            else:
                # Codo o zigzag: Derecha - Izquierda (DI)
                return self.__rotacionDobleDerechaIzquierda(nodoAct)

        # CASO C: Está en el rango permitido (-1, 0, 1), no se hace nada
        return nodoAct

    # def __rebalancear(self, nodoAct: nodo):
    #     self.__actualizarBalance(nodoAct)
    #     bal = nodoAct.getBal()

    #     # Desbalance hacia la izquierda (bal <= -2)
    #     if bal < -1:
    #         if self.__calcularBalance(nodoAct.getIzq()) <= 0:
    #             # Caso Izquierda-Izquierda (Línea recta)
    #             return self.__rotacionDerecha(nodoAct)
    #         else:
    #             # Caso Izquierda-Derecha (Zigzag)
    #             return self.__rotacionDobleIzquierdaDerecha(nodoAct)

    #     # Desbalance hacia la derecha (bal >= 2)
    #     if bal > 1:
    #         if self.__calcularBalance(nodoAct.getDer()) >= 0:
    #             # Caso Derecha-Derecha (Línea recta)
    #             return self.__rotacionIzquierda(nodoAct)
    #         else:
    #             # Caso Derecha-Izquierda (Zigzag)
    #             return self.__rotacionDobleDerechaIzquierda(nodoAct)

    #     return nodoAct

    # -------------------- INSERTAR --------------------
    def insertar(self, valor):
        self.__raiz = self.__insertarRec(self.__raiz, valor)

    def __insertarRec(self, nodoAct: nodo, valor):
        if nodoAct is None:
            return nodo(valor)

        if valor == nodoAct.getValor():
            print(f"Error: la clave {valor} ya existe en el árbol")
            return nodoAct
        elif valor < nodoAct.getValor():
            nodoAct.setIzq(self.__insertarRec(nodoAct.getIzq(), valor))
        else:
            nodoAct.setDer(self.__insertarRec(nodoAct.getDer(), valor))

        # Al regresar de la recursión, rebalancea y retorna el nodo resultante
        return self.__rebalancear(nodoAct)

    # -------------------- SUPRIMIR --------------------
    def suprimir(self, valor):
        self.__raiz = self.__suprimirRec(self.__raiz, valor)

    def __suprimirRec(self, nodoAct: nodo, valor):
        if nodoAct is None:
            print(f"Error: El elemento {valor} no existe")
            return None

        if valor < nodoAct.getValor():
            nodoAct.setIzq(self.__suprimirRec(nodoAct.getIzq(), valor))
        elif valor > nodoAct.getValor():
            nodoAct.setDer(self.__suprimirRec(nodoAct.getDer(), valor))
        else:
            # Encontró el nodo a suprimir
            # Caso 1: Hoja
            if nodoAct.getIzq() is None and nodoAct.getDer() is None:
                return None
            # Caso 2: Un solo hijo
            elif nodoAct.getIzq() is None:
                return nodoAct.getDer()
            elif nodoAct.getDer() is None:
                return nodoAct.getIzq()
            # Caso 3: Dos hijos (reemplazo por el mayor del subárbol izquierdo)
            else:
                maximoValor = self.__buscarMaximo(nodoAct.getIzq())
                nodoAct.setValor(maximoValor)
                nodoAct.setIzq(self.__suprimirRec(nodoAct.getIzq(), maximoValor))

        # Al volver hacia arriba, rebalancea el nodo actual
        return self.__rebalancear(nodoAct)

    def __buscarMaximo(self, nodoAct: nodo):
        while nodoAct.getDer() is not None:
            nodoAct = nodoAct.getDer()
        return nodoAct.getValor()

    # -------------------- BUSCAR Y NAVEGACIÓN --------------------
    def buscar(self, valor):
        return self.__busquedaRec(self.__raiz, valor)

    def __busquedaRec(self, nodoAct: nodo, valor):
        if nodoAct is None:
            return False
        elif nodoAct.getValor() == valor:
            return True
        elif valor < nodoAct.getValor():
            return self.__busquedaRec(nodoAct.getIzq(), valor)
        else:
            return self.__busquedaRec(nodoAct.getDer(), valor)

    def __obtenerNodo(self, nodoAct: nodo, valor):
        if nodoAct is None or nodoAct.getValor() == valor:
            return nodoAct
        if valor < nodoAct.getValor():
            return self.__obtenerNodo(nodoAct.getIzq(), valor)
        return self.__obtenerNodo(nodoAct.getDer(), valor)

    # -------------------- NIVEL, HOJA, HIJO, PADRE, CAMINO --------------------
    def nivel(self, valor):
        return self.__nivelRec(self.__raiz, valor, 1)

    def __nivelRec(self, nodoAct: nodo, valor, nivel):
        if nodoAct is None:
            return -1
        elif nodoAct.getValor() == valor:
            return nivel
        elif valor < nodoAct.getValor():
            return self.__nivelRec(nodoAct.getIzq(), valor, nivel + 1)
        else:
            return self.__nivelRec(nodoAct.getDer(), valor, nivel + 1)

    def hoja(self, valor):
        nodoBuscado = self.__obtenerNodo(self.__raiz, valor)
        if nodoBuscado is not None:
            return nodoBuscado.getIzq() is None and nodoBuscado.getDer() is None
        return False

    def hijo(self, padre, hijo):
        nodoPadre = self.__obtenerNodo(self.__raiz, padre)
        if nodoPadre is None:
            print(f"Error: El nodo {padre} no existe")
            return False
        if nodoPadre.getIzq() is not None and nodoPadre.getIzq().getValor() == hijo:
            return True
        if nodoPadre.getDer() is not None and nodoPadre.getDer().getValor() == hijo:
            return True
        return False

    def padre(self, padre, hijo):
        return self.hijo(padre, hijo)

    def camino(self, valor):
        camino = []
        self.__caminoRec(self.__raiz, valor, camino)
        return camino

    def __caminoRec(self, nodoAct: nodo, valor, camino):
        if nodoAct is None:
            camino.clear()
            return False
        camino.append(nodoAct.getValor())
        if nodoAct.getValor() == valor:
            return True
        elif valor < nodoAct.getValor():
            return self.__caminoRec(nodoAct.getIzq(), valor, camino)
        else:
            return self.__caminoRec(nodoAct.getDer(), valor, camino)

    # -------------------- RECORRIDOS --------------------
    def inOrden(self):
        self.__inOrdenRec(self.__raiz)
        print()

    def __inOrdenRec(self, nodoAct: nodo):
        if nodoAct is not None:
            self.__inOrdenRec(nodoAct.getIzq())
            print(nodoAct.getValor(), end=" ")
            self.__inOrdenRec(nodoAct.getDer())

    def preOrden(self):
        self.__preOrdenRec(self.__raiz)
        print()

    def __preOrdenRec(self, nodoAct: nodo):
        if nodoAct is not None:
            print(nodoAct.getValor(), end=" ")
            self.__preOrdenRec(nodoAct.getIzq())
            self.__preOrdenRec(nodoAct.getDer())

    def postOrden(self):
        self.__postOrdenRec(self.__raiz)
        print()

    def __postOrdenRec(self, nodoAct: nodo):
        if nodoAct is not None:
            self.__postOrdenRec(nodoAct.getIzq())
            self.__postOrdenRec(nodoAct.getDer())
            print(nodoAct.getValor(), end=" ")