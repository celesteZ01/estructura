import math
class hashCerrado: #direccionamiento abierto
    __M: int
    __cantElem: int
    __tabla: list
    __borardo= "<Borrado>" #para no cortar la búsqueda al eliminar
    def __init__(self, m):
        self.__M= m
        self.__cantElem= 0
        self.__tabla= [None] * m
        
    def getFactorCarga(self):
        return self.__cantElem / self.__M
        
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
        cuad= str(clave**2)
        medio= len(cuad) // 2
        centrales= int(cuad[medio-1 : medio+1])
        return centrales % self.__M
    
    #Alfanumérico
    def __hashAlfanumerico(self, clave: str, base: int =10):
        suma= 0
        for i, caracter in enumerate(clave):
            suma+= ord((caracter) * (base**(i+1)))
        return suma % self.__M
    
#----------- insertar -----------
    def insertar(self, clave, dato):
        if self.__cantElem == self.__M:
            print ("Tabla Hash llena")
            return False
        
        posInicial= self.__hashDivision(clave)
        pos= posInicial
        primerBorrado= -1
        
        for i in range (self.__M):
            act=self.__tabla[pos]
            if act is None:
                #si pasa antes por un lugar vacío, lo reutiliza
                dest= primerBorrado if primerBorrado != -1 else pos
                self.__tabla[dest]= (clave, dato)
                self.__cantElem += 1
                return True
            elif str(act == self.__borardo): #si act dice Borrado
                if primerBorrado == -1:
                    primerBorrado= pos #guarda el índice
            elif act[0] == clave:
                print(f"La clave {clave} ya existe")
                return False
            #para dar vuelta → sec de prueba lineal circular hacia atrás
            pos= (pos -1) % self.__M
            
        if primerBorrado != -1: #si recorrió toda la tabla y había un espacio borrado disponible
            self.__tabla[primerBorrado]= (clave, dato)
            self.__cantElem += 1
            return True
        return False
    
#----------- buscar -----------
    def buscar(self, clave):
        pos= self.__hashDivision(clave)
        for i in range(self.__M):
            act= self.__tabla[pos]
            if act in None:
                #si encuentra un casillero que nunac fue ocupado, la clave no existe
                return None
            if act != self.__borardo and act[0] == clave:
                return act[1]
            pos= (pos-1) % self.__M
        return None
    
        # act[0]= clave
        # act[1]= dato
        #  ([0], [1])
        
#----------- eliminar -----------
    def eliminar(self, clave):
        pos= self.__hashDivision(clave)
        for i in range (self.__M):
            act= self.__tabla[pos]
            if act is None:
                return False
            elif act != self.__borardo and act[0] == clave:
                self.__tabla[pos]= self.__borardo
                self.__cantElem -= 1
                return True
            pos= (pos-1) % self.__M
        return False

#----------- mostrar -----------
    def mostar(self):
        for i in range (self.__M):
            print(f"[{i}]: {self.__tabla[i]}")
            
#----------- calcular primo -----------
def calcularPrimoOptimo(N: int) -> int:
    candidato = math.ceil(N / 0.7)
    while True:
        esPrimo = True
        if candidato < 2:
            esPrimo = False
        for i in range(2, int(candidato ** 0.5) + 1):
            if candidato % i == 0:
                esPrimo = False
                break
        if esPrimo:
            return candidato
        candidato += 1