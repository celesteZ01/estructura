#implementar el objeto de dato del TAD hashing
#Hash Encadenado
class nodoEnc: #solo sig tiene set
    __clave: int
    __dato: object
    __sig: object
    
    def __init__(self, clave, dato):
        self.__clave= clave
        self.__dato= dato
        self.__sig= None
    
    def getClave(self):
        return self.__clave
    def getDato(self):
        return self.__dato
    def getSig(self):
        return self.__sig
    def setSig(self, s):
        self.__sig= s
        
    
class hashEnc:
    __M: int
    __tabla: list
    
    def __init__(self, cantClaves):
        self.__M= self.__obtenerPrimo(cantClaves)
        self.__tabla= [None] * self.__M
        
    def __esPrimo(self, num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True
    
    def __obtenerPrimo(self, num):
        while not self.__esPrimo(num):
            num += 1
        return num

#Hash Cerrado - Direccionamiento abierto
class hashCerrado:
    __M: int
    __cantElem: int
    __tabla: list
    __borrado="<borrado>"
    
    def __init__(self, cantClaves):
        self.__M=  self.__obtenerPrimo(cantClaves)
        self.__cantElem= 0
        self.__tabla= [None] * self.__M
    
    def getFactorCarga(self):
        return self.__cantElem / self.__M
    
    def __esPrimo(self, num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True
    
    def __obtenerPrimo(self, num):
        while not self.__esPrimo(num):
            num += 1
        return num

#Hash Buckets
class bucket:
    __M: int
    __b: int
    __tabla: list
    __contador: list
    __overflow:list
    __cantOv: int
    
    def __init__(self, cantClaves, b):
        self.__M= self.__obtenerPrimo(cantClaves // b)
        self.__b= b
        self.__tabla= [[None] * b for i in range(self.__M)]
        self.__contador= [0] * self.__M
        self.__overflow= [None] * (cantClaves // 5)
        self.__cantOv= 0
    
    def __esPrimo(self, num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return  True
    
    def __obtenerPrimo(self, num):
        while not self.__esPrimo(num):
            num += 1
        return num