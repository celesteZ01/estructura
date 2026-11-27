#Implementar el objeto de dato de todos los TAD árboles
#ABB- árbol binario de búsqueda
class nodoABB: #todos tienen set y get
    __valor: int
    __izq: object
    __der: object
    
    def __init__(self, val):
        self.__valor= val
        self.__izq= None
        self.__der=None
        
    def getValor(self):
        return self.__valor
    def setValor(self, val):
        self.__valor= val
    
    def getIzq(self):
        return self.__izq
    def setIzq(self, i):
        self.__izq= i
    
    def getDer(self):
        return self.__der
    def setDer(self, d):
        self.__der= d
        
class abb:
    __raiz: nodoABB
    
    def __init__(self):
        self.__raiz= None
        
#AVL- árbol balanceado
class nodoAVL: #todos tienen set y get
    __valor: int
    __izq: object
    __der: object
    __bal: int
    
    def __init__(self, v):
        self.__valor= v
        self.__izq= None
        self.__der= None
        self.__bal= 0
        
    def getValor(self):
        return self.__valor
    def setValor(self, v):
        self.__valor= v
        
    def getIzq(self):
        return self.__izq
    def setIzq(self, i):
        self.__izq= i
        
    def getDer(self):
        return self.__der
    def setDer(self, d):
        self.__der= d
    
    def getBal(self):
        return self.__bal
    def setBal(self, b):
        self.__bal= b
        
class AVL:
    __raiz: nodoAVL
    
    def __init__(self):
        self.__raiz= None
        
#AB- árbol multicamino 
class nodoAB: #orden tiene get, los demás tienen set y get... claves e hijos también tienen cant
    __orden:int #orden
    __clave: list
    __hijos: list
    __esHoja: bool
    
    def __init__(self, orden, hoja=True):
        self.__orden= orden
        self.__clave= []
        self.__hijos= []
        self.__esHoja= hoja #True → no tiene hijos
        
    def getOrden(self):
        return self.__orden
    
    def getClave(self):
        return self.__clave
    def setClave(self, c:list):
        self.__clave= c
    def cantClave(self):
        return len(self.__clave)
        
    def getHijos(self):
        return self.__hijos
    def setHijos(self, h: list):
        self.__hijos= h
    def cantHijos(self):
        return len(self.__hijos)
    
    def getHoja(self):
        return self.__esHoja
    def setHoja(self, h: bool):
        self.__esHoja= h
        
class AB:
    __raiz: nodoAB
    __capacidad: int
    
    def __init__(self, cap):
        self.__capacidad= cap
        self.__raiz= nodoAB(cap, hoja=True)
        
#AB+ - árbol multicamino plus?
class nodoABPLUS: #orden solo tiene get, clave e hijos tienen get, set y cant, los demás tienen get y set
    __orden: int
    __clave: list
    __hijos: list
    __esHoja:bool
    __sig: object
    
    def __init__(self, orden, hoja=True):
        self.__orden= orden
        self.__clave=[]
        self.__hijos=[]
        self.__esHoja=hoja
        self.__sig=None
        
    def getOrden(self):
        return self.__orden
    
    def getClave(self):
        return self.__clave
    def setClave(self, c):
        self.__clave= c
    def cantClave(self):
        return len(self.__clave)
    
    def getHijos(self):
        return self.__hijos
    def setHijos(self, hi):
        self.__hijos= hi
    def cantHijos(self):
        return len(self.__hijos)
    
    def getHoja(self):
        return self.__esHoja
    def setHoja(self, ho):
        self.__esHoja=ho
        
    def getSig(self):
        return self.__sig
    def setSig(self, sig):
        self.__sig=sig

class ABPLUS:
    __raiz: nodoABPLUS
    __capacidad: int
    
    def __init__(self, cap):
        self.__capacidad= cap
        self.__raiz=nodoABPLUS(cap, hoja=True)
        
#montículo binario - no tiene nodo
class montBin:
    __elementos: list
    
    def __init__(self):
        self.__elementos=[]
    
    def getElemento(self):
        return list(self.__elementos) #retorna una copia para proteger la interna
    
    def __padre(self, i):
        return (i-1) // 2
    
    def __hijoIzq(self, i):
        return 2 * i + 1
    
    def __hijoDer(self, i):
        return 2 * i + 2
    
    def __intercambiar(self, i, j):
        self.__elementos[i], self.__elementos[j]=(
            self.__elementos[j], self.__elementos[i]
        )
        
    def tamano(self):
        return len(self.__elementos)