#Ejercicio 1:  Considere trabajar con el TAD árbol binario de búsqueda.
#a)	Defina el objeto de datos.
#b)	Especifique e implemente la operación  que cuente la cantidad de nodos que tienen un solo descendiente directo. 

class nodo:
    __valor: int
    __izq: object
    __der: object
    
    def __init__(self, v):
        self.__valor= v
        self.__izq= None
        self.__der=None
        
    def getValor(self):
        return self.__valor
    def getIzq(self):
        return self.__izq
    def getDer(self):
        return self.__der
    def setValor(self, v):
        self.__valor= v
    def setIzq(self, i):
        self.__izq= i
    def setDer(self, d):
        self.__der=d
        
class ABB:
    __raiz: nodo
    def __init__(self):
        self.__raiz= None
    
    #Nombre/Sintáxis: unDescendiente(A)
    #Entrada: arbol binario de busqueda
    #Precondición: que el abb esté creado e inicializado
    #Salida: numero entero que indica cuantos nodos tienen un solo descendiente directo
    
    def unDescendiente(self):
        return self.__unDRec(self.__raiz)
    
    def __unDRec(self, nodoAct):
        cant=0
        
        if nodoAct is None:
            return 0 #si el árbol está vacío retorna 0
        elif (nodoAct.getIzq() is None and nodoAct.getDer() is not None) or (nodoAct.getDer() is None and nodoAct.getIzq() is not None):
            cant=1 #cuenta el nodo
        
        #llamada recursiva para recorrer el árbol izquierdo y el derecho por separado.    
        cantIzq= self.__unDRec(nodoAct.getIzq()) 
        cantDer= self.__unDRec(nodoAct.getDer())
        total= cant + cantDer + cantIzq
        return total
  
  
    
#Ejercicio 2: Considere trabajar con el TAD hashing, con la política de manejo de colisiones: Buckets.
#a.	Defina el objeto de datos, considerando aproximadamente 800 claves.
#b.	Implemente la función hash a usar.
#c.	Especifique e implemente la operación insertar_clave.
 
class Buckets:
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
        for i in range(2, int(num ** 0.5) +1):
            if num % i == 0: 
                return False
        return True 
    
    def __obtenerPrimo(self, num):
        while not self.__esPrimo(num):
            num += 1
        return num
    
    def FuncionDivision(self, clave):
        return clave % self.__M
    
    #Nombre/Sintáxis: insertar_clave(H, clave, dato)
    #Entrada: una tabla Hash con manejo de colisiones buckets, una clave y un dato asociado
    #Precondición: que la tabla hash esté creada e inicializada
    #Salida: si la clave ya existe muestra en pantalla que ya existe y retorna false, si está llena y no puede insertar, muestra en pantalla que las áreas están llenas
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



#Ejercicio 3: : Considere el TAD digrafo, formado por N vértices.
#a)	Defina  el objeto de datos.
#b)Especifique e implemente la operación que muestre todos los nodos sumidero, para ello implemente las operaciones grado de entrada  y grado de salida

import math
class nodo:
    __vert: int
    __peso: int
    __sig: object
    
    def __init__(self, v, p=1):
        self.__vert= v
        self.__peso= p
        self.__sig= None
    
    def getVertice(self):
        return self.__vert
    def getPeso(self):
        return self.__peso
    def getSig(self):
        return self.__sig
    def setSig(self, s):
        self.__sig= s
        
class digrafoEnc:
    __cantNodos: int
    __listas: list
    
    def __init__(self, cant):
        self.__cantNodos= cant
        self.__listas= [None] * cant
    
    def adyacente(self, u): #no lo piden pero por las dudas
        lista=[]
        act=self.__listas(u)
        while act is not None:
            lista.append(act.getVertice())
            act=act.getSig()
            return lista
        
    def gradoEntrada(self, u):
        cont= 0
        for i in range(self.__cantNodos):
            act=self.__listas[i]
            while act is not None:
                if act.getVertice() == u:
                    cont += 1
                act= act.getSig()
        return cont
        
    def gradoSalida(self, u):
        return len(self.adyacente(u))
    
    def nodoSumidero(self, u):
        return self.gradoEntrada(u) > 0 and self.gradoSalida(u) == 0
    
    #Nombre/Sintáxis: mostrarSumidero(G)
    #Entrada: un digrafo G de N vértices
    #Precondición: que el digrafo esté creado e inicializado
    #Salida: muestra en pantalla todos los vértices de G que son nodo sumidero
    def mostrarSumidero(self):
        print("Nodos sumideros: \n")
        for u in range(self.__cantNodos):
            if self.nodoSumidero(u):
                print(f"Vértice: {u}")