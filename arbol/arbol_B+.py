class nodoB_plus:
    __orden: int
    __claves: list
    __hijos: list
    __esHoja: bool
    __sig: object

    def __init__(self, orden: int, hoja: bool = True):
        self.__orden = orden
        self.__claves = []
        self.__hijos = []
        self.__esHoja = hoja
        self.__sig = None

    # --- GETTERS ---
    def getOrden(self) -> int:
        return self.__orden

    def getClaves(self) -> list:
        return self.__claves

    def getHijos(self) -> list:
        return self.__hijos

    def getHoja(self) -> bool:
        return self.__esHoja

    def getSig(self):
        return self.__sig

    # --- SETTERS ---
    def setClaves(self, nuevasClaves: list):
        self.__claves = nuevasClaves

    def setHijos(self, nuevosHijos: list):
        self.__hijos = nuevosHijos

    def setHoja(self, valor: bool):
        self.__esHoja = valor

    def setSig(self, siguienteNodo):
        self.__sig = siguienteNodo

    # --- MÉTODOS AUXILIARES ---
    def cantClaves(self) -> int:
        return len(self.__claves)

    def cantHijos(self) -> int:
        return len(self.__hijos)


class ArbolB_plus:
    __raiz: nodoB_plus
    __orden: int

    def __init__(self, orden: int):
        self.__orden = orden
        self.__raiz = nodoB_plus(orden, hoja=True)

    # -------------------- BÚSQUEDA --------------------
    def buscar(self, clave: int) -> bool:
        """
        En el Árbol B+, la búsqueda SIEMPRE desciende hasta una hoja,
        ya que los nodos internos solo contienen claves de guía (índice).
        """
        return self.__buscarRec(self.__raiz, clave)

    def __buscarRec(self, nodoAct: nodoB_plus, clave: int) -> bool:
        claves = nodoAct.getClaves()
        i = 0
        while i < len(claves) and clave >= claves[i]:
            i += 1

        # Si ya llegamos a una hoja, confirmamos si la clave está físicamente guardada
        if nodoAct.getHoja():
            return clave in claves

        # Si es nodo interno, bajamos por el camino correspondiente
        return self.__buscarRec(nodoAct.getHijos()[i], clave)

    # -------------------- IN-ORDEN --------------------
    def inOrden(self):
        """
        Aprovecha la lista enlazada horizontal (__sig) de las hojas.
        Baja directo a la primera hoja y recorre de forma lineal sin recursión.
        """
        actual = self.__raiz
        if actual is None:
            return

        # 1. Bajamos en línea recta por el extremo izquierdo
        while not actual.getHoja():
            actual = actual.getHijos()[0]

        # 2. Caminamos horizontalmente por el enlace __sig
        while actual is not None:
            for clave in actual.getClaves():
                print(clave, end=" ")
            actual = actual.getSig()
        print()

    # -------------------- ALTURA --------------------
    def altura(self) -> int:
        nivel = 0
        actual = self.__raiz
        while actual is not None:
            nivel += 1
            if actual.getHoja():
                break
            actual = actual.getHijos()[0]
        return nivel

    # -------------------- INSERCIÓN --------------------
    def insertar(self, clave: int):
        raiz = self.__raiz
        # Si la raíz se llena (alcanza M - 1 claves), explota hacia arriba
        if raiz.cantClaves() == self.__orden - 1:
            nuevaRaiz = nodoB_plus(self.__orden, hoja=False)
            nuevaRaiz.getHijos().append(self.__raiz)
            self.__dividirHijo(nuevaRaiz, 0)
            self.__raiz = nuevaRaiz
            self.__insertarNoLleno(self.__raiz, clave)
        else:
            self.__insertarNoLleno(raiz, clave)

    def __dividirHijo(self, padre: nodoB_plus, indiceHijo: int):
        hijosPadre = padre.getHijos()
        clavesPadre = padre.getClaves()

        hijoLleno = hijosPadre[indiceHijo]
        esHoja = hijoLleno.getHoja()
        nuevoHermano = nodoB_plus(self.__orden, hoja=esHoja)

        clavesHijo = hijoLleno.getClaves()
        t = (self.__orden - 1) // 2

        if esHoja:
            # --- DIVISIÓN DE UNA HOJA (B+) ---
            # 1. La clave de subida es el primer elemento de la mitad derecha
            claveSubida = clavesHijo[t]
            # 2. Las claves se reparten: la clave se copia arriba pero QUEDA abajo
            nuevoHermano.setClaves(clavesHijo[t:])
            hijoLleno.setClaves(clavesHijo[:t])

            # 3. Mantenimiento de la lista enlazada horizontal
            nuevoHermano.setSig(hijoLleno.getSig())
            hijoLleno.setSig(nuevoHermano)

        else:
            # --- DIVISIÓN DE UN NODO INTERNO (Igual al Árbol B tradicional) ---
            claveSubida = clavesHijo[t]
            # La clave del medio asciende y NO se queda abajo
            nuevoHermano.setClaves(clavesHijo[t + 1 :])
            hijoLleno.setClaves(clavesHijo[:t])

            # Repartimos las referencias a los hijos
            hijosHijo = hijoLleno.getHijos()
            nuevoHermano.setHijos(hijosHijo[t + 1 :])
            hijoLleno.setHijos(hijosHijo[: t + 1])

        # Se acomodan el nuevo nodo y la clave que subió en el nodo padre
        hijosPadre.insert(indiceHijo + 1, nuevoHermano)
        clavesPadre.insert(indiceHijo, claveSubida)

    def __insertarNoLleno(self, nodoAct: nodoB_plus, clave: int):
        claves = nodoAct.getClaves()
        i = len(claves) - 1

        if nodoAct.getHoja():
            # Inserción ordenada en la hoja
            claves.append(0)
            while i >= 0 and clave < claves[i]:
                claves[i + 1] = claves[i]
                i -= 1
            claves[i + 1] = clave
        else:
            # Búsqueda del camino descendente en nodo interno
            while i >= 0 and clave < claves[i]:
                i -= 1
            i += 1

            hijo = nodoAct.getHijos()[i]
            if hijo.cantClaves() == self.__orden - 1:
                self.__dividirHijo(nodoAct, i)
                # Al partirse, si la clave es mayor o igual a la que subió, vamos al hermano derecho
                if clave >= nodoAct.getClaves()[i]:
                    i += 1

            self.__insertarNoLleno(nodoAct.getHijos()[i], clave)