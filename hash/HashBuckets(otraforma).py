class bucket:
    __M:int
    __b:int
    __tabla:list
    __contador: list
    __overflow: list
    __cantOv: int
    
    def __init__(self, cantClaves: int= 800, b: int= 4):
        self.__b= b
        self.__M= self.__obtenerPrimo(cantClaves // b)
        #Área primaria fija: M filas x b columnas
        self.__tabla=[[None] * b for i in range(self.__M)]
        self.__contador= [0] * self.__M
        #Área de overflow fija: (ej con el 20% de claves) 
        self.__overflow= [None] * (cantClaves // 5)
        self.__cantOv= 0
        
    def __esPrimo(self, num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) +1): #divide num por todos lo numeros de i desde el 2 hasta la raíz cuad de num
            if num % i == 0: #si el resto da 0, no es primo
                return False
        return True # si termina el ciclo for y ningún numero lo pudo dividir de forma exacta, entonces si es primo.
    
    def __obtenerPrimo(self, num):
        while not self.__esPrimo(num):
            num += 1
        return num
    
    def FuncionDivision(self, clave):
        return clave % self.__M
    
    def insertar_clave(self, clave, dato):
        pos= self.FunciónDivision(clave)
        #busca que no esté
        if self.buscar(clave) is not None:
            print("La clave ya existe")
            return False
        #inserta en el área primaria
        if self.__contador[pos] < self.__b: #matriz
            col= self.__contador[pos]
            self.__tabla[pos][col]= (clave, dato)
            self.__contador[pos] += 1
        #o inserta en el área de overflow
        elif self.__cantOv < len(self.__overflow): #lista
            self.__overflow[self.__cantOv]= (clave, dato)
            self.__cantOv += 1
        else:
            print("área primaria y overflow llenos") 
            
# ----------- Funciones de Transformación -----------

    # División
    def __hashDivision(self, clave: int) -> int:
        return clave % self.__M

    # Extracción (toma los dos últimos dígitos)
    def __hashExtraccion(self, clave: int) -> int:
        extr = int(str(clave)[-2:])
        return extr % self.__M

    # Plegado (corta de atrás hacia adelante en bloques de dos dígitos)
    def __hashPlegado(self, clave: int) -> int:
        suma = 0
        while clave > 0:
            suma += clave % 1000   # Extrae bloques de 3 dígitos
            clave //= 1000
        return suma % self.__M

    # Cuadrado Medio (toma dos dígitos centrales del cuadrado)
    def __hashCuadradoMedio(self, clave: int) -> int:
        cuad = str(clave ** 2)
        if len(cuad) < 2:
            centrales = int(cuad)
        else:
            medio = len(cuad) // 2
            centrales = int(cuad[medio - 1 : medio + 1])
        return centrales % self.__M

    # Alfanumérico 
    def __hashAlfanumerico(self, clave: str, base: int = 10) -> int:
        suma = 0
        for i, caracter in enumerate(clave):
            suma += ord(caracter) * (base ** (i + 1))
        return suma % self.__M

    # ----------- Buscar -----------
    def buscar(self, clave):
        cubo = self.__hashDivision(clave)

        # 1. Búsqueda secuencial dentro del cubo primario
        for col in range(self.__contador[cubo]):
            if self.__tabla[cubo][col][0] == clave:
                return self.__tabla[cubo][col][1]

        # 2. Si el cubo primario está lleno, puede haber desbordado al overflow
        if self.__contador[cubo] == self.__b:
            for i in range(self.__cantOv):
                if self.__overflow[i][0] == clave:
                    return self.__overflow[i][1]

        return None

    # ----------- Mostrar -----------
    def mostrar(self):
        print("-- Área primaria --")
        for i in range(self.__M):
            print(f"Cubo [{i}] (cont={self.__contador[i]}): {self.__tabla[i]}")

        print("-- Área de overflow --")
        for i in range(self.__cantOv):
            print(f"Overflow [{i}]: {self.__overflow[i]}")