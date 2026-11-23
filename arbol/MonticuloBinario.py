class MonticuloMaximo:
    __elementos: list

    def __init__(self):
        # Usamos una lista dinámica interna indexada desde 0
        self.__elementos = []

    # --- MÉTODOS PRIVADOS DE NAVEGACIÓN (Aritmética de índices base 0) ---
    def __padre(self, i: int) -> int:
        return (i - 1) // 2

    def __hijoIzq(self, i: int) -> int:
        return 2 * i + 1

    def __hijoDer(self, i: int) -> int:
        return 2 * i + 2

    def __intercambiar(self, i: int, j: int):
        self.__elementos[i], self.__elementos[j] = (
            self.__elementos[j],
            self.__elementos[i],
        )

    # --- GETTERS Y MÉTODOS DE ESTADO ---
    def getElementos(self) -> list:
        # Retorna una copia de la lista para proteger la interna
        return list(self.__elementos)

    def tamano(self) -> int:
        return len(self.__elementos)

    def estaVacio(self) -> bool:
        return len(self.__elementos) == 0

    def obtenerMaximo(self) -> int:
        """Retorna el elemento máximo (raíz) en O(1) sin eliminarlo."""
        if self.estaVacio():
            raise IndexError("El montículo está vacío")
        return self.__elementos[0]

    # --- OPERACIÓN FLOTAR (Sift-Up) ---
    def __flotar(self, indice: int):
        """
        Sube el elemento por la rama comparándolo con su padre
        mientras sea mayor que este.
        """
        while indice > 0 and self.__elementos[indice] > self.__elementos[self.__padre(indice)]: #self.__elementos[indice] < self.__elementos[self.__padre(indice)] #min-heap < #max-heap >
            padre = self.__padre(indice)
            self.__intercambiar(indice, padre)
            indice = padre

    # --- OPERACIÓN HUNDIR (Sift-Down) ---
    def __hundir(self, indice: int):
        """
        Baja el elemento comparándolo con sus dos hijos.
        Se intercambia con el hijo MAYOR para preservar la propiedad de Max-Heap.
        """
        tam = self.tamano()
        while self.__hijoIzq(indice) < tam:
            mayor = self.__hijoIzq(indice)
            der = self.__hijoDer(indice)

            # Si existe el hijo derecho y es más grande que el izquierdo
            if der < tam and self.__elementos[der] > self.__elementos[mayor]: #min-heap <
                mayor = der

            # Si el elemento actual ya es mayor o igual que sus dos hijos, frenamos
            if self.__elementos[indice] >= self.__elementos[mayor]: #min-heap <=
                break

            # Si no, intercambiamos y seguimos bajando
            self.__intercambiar(indice, mayor)
            indice = mayor

    # --- INSERCIÓN ---
    def insertar(self, clave: int):
        """
        1. Agrega el nuevo elemento al final de la lista.
        2. Lo hace flotar hasta su lugar correcto.
        Complejidad: O(log n)
        """
        self.__elementos.append(clave)
        self.__flotar(len(self.__elementos) - 1)

    # --- EXTRACCIÓN DEL MÁXIMO ---
    def extraerMaximo(self) -> int:
        """
        1. Guarda el valor de la raíz.
        2. Mueve el último elemento de la lista a la raíz.
        3. Lo hunde hasta restablecer la propiedad de Max-Heap.
        Complejidad: O(log n)
        """
        if self.estaVacio():
            raise IndexError("No se puede extraer de un montículo vacío")

        if self.tamano() == 1:
            return self.__elementos.pop()

        raiz = self.__elementos[0]
        # Movemos el último al primer casillero
        self.__elementos[0] = self.__elementos.pop()
        # Restablecemos la propiedad de orden
        self.__hundir(0)

        return raiz