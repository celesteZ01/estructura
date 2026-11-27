import math
class buckets:
    __M: int                #cant de cubos del área primaria
    __b: int                #capacidad de elementos por cubos (buckets)
    __totalFilas: int       # M + 20% → para área de overflow
    __tabla: list           #matriz de [__totalFilas] [__buck]
    __contadores: list
    
    def __init__(self, m, b):
        self.__M= m
        self.__b= b
        extraoverflow= max(1, math.ceil (m * 0.20))
        self.__totalFilas= m + extraoverflow
        self.__tabla= [[None] * b for i in range(self.__totalFilas)]
        self.__contadores= [0] * self.__totalFilas
        
#----------- Funciones de Transformación -----------

    #División
    def __hashDivision(self, clave): #hace el calculo, devuelve el resto
        return clave % self.__M
    
    #Extracción
    def __hashExtraccion(self, clave): #toma los dos últimos dígitos
        extr= int(str(clave)[-2:])
        return extr % self.__M
    
    #Plegado
    def __hashPlegado(self, clave): #corta de atrás hacia adelante en bloques de dos dígitos
        texto= str(clave)
        suma= 0
        for i in range (len(texto), 0, -2):
            inicio= max(0, i-2)
            suma += int(texto[inicio:i])
        return suma % self.__M
    
    #Cuadrado Medio
    def __hashcuadradoMedio(self, clave): #busca el punto medio del string y toma dos dígitos centrales
        cuad= str(clave ** 2)
        medio= len(cuad) // 2
        centrales= int(cuad[medio-1 : medio+1])
        return centrales % self.__M
    
    #Alfanumérico
    def __hashAlfanumerico(self, clave: str, base: int =10):
        suma= 0
        for i, caracter in enumerate(clave):
            suma+= ord(caracter) * (base**(i+1))
        return suma % self.__M
    
#----------- insertar -----------
    def insertar(self, clave, dato):
        cubo= self.__hashDivision(clave)
        # 1. verificar que no existe ni en el cubo primario, ni en el área de overflow
        if self.buscar(clave) is not None:
            print(f"Error: la clave {clave} ya existe")
            return False
        
        # 2. insertar en el área primaria (acceso directo al cubo)
        if self.__contadores[cubo] < self.__b:
            col= self.__contadores[cubo]
            self.__tabla[cubo][col]= (clave, dato)
            self.__contadores[cubo] +=1
            return True
            
        # 3. si el cubo está lleno, busca lugar en el área de overflow(filas M hasta totalFilas -1)
        for filaOv in range (self.__M, self.__totalFilas):
            if self.__contadores[filaOv] < self.__b:
                col= self.__contadores[filaOv] 
                self.__tabla[filaOv][col]= (clave, dato)
                self.__contadores[filaOv] += 1
                return True
            
        print("Error: Área priamria y área de overflow completamente llenas")
        return False

#----------- buscar -----------
    def buscar(self, clave):
        cubo= self.__hashDivision(clave)
        
        #1. busqueda secuencial dentro del cubo primario
        for col in range (self.__contadores[cubo]):
            if self.__tabla[cubo][col][0] == clave:
                return self.__tabla[cubo][col][1]
            
        # 2. si el cubo está lleno, puede haber desbordado el área de overflow
        if self.__contadores[cubo] == self.__b:
            for filaOv in range (self.__M, self.__totalFilas):
                for col in range (self.__contadores[filaOv]):
                    if self.__tabla[filaOv][col][0] == clave:
                        return self.__tabla[filaOv][col][1]           
        return None
    
#----------- mostrar -----------
    def mostrar (self):
        print("-- Área primaria --")
        for i in range (self.__M):
            print(f"Cubo [{i}] (cont={self.__contadores[i]}): {self.__tabla[i]}")
        print("-- Área de overflow --")
        for i in range (self.__M, self.__totalFilas):
            print(f"Overflow [{i}] (cont={self.__contadores[i]}): {self.__tabla[i]}")