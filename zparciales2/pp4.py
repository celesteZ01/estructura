#Ejerecicio1 - considere el TAD arbol binario de búsqueda
#a)Construya el obeto de datos.
#b)implemente el método grado de un nodo
#c)implemente un método que usando el método pedido en el item b, muestre el valor de las claves de los nodos hojas de un ABB
#d)calcule el T(N) de la operación construida en el inciso b) e indique a que orden de complejidad pertenece

class nodo:
    __valor: int
    __izq: object
    __der: object
    
    def __init__(self, v):
        self.__valor=v
        self.__izq= None
        self.__der= None
        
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
        self.__der= d

class abb:
    __raiz: nodo
    
    def __init__(self):
        self.__raiz=None
    
    def __buscarNodo(self, nodoAct, valor):
        if nodoAct is None or nodoAct.getValor() == valor:
            return nodoAct
        elif valor < nodoAct.getValor():
            return self.__buscarNodo(nodoAct.getIzq(), valor)
        else:
            return self.__buscarNodo(nodoAct.getDer(), valor)
        
    def gradoNodo(self, valor):
        nodoBuscado= self.__buscarNodo(self.__raiz, valor)
        if nodoBuscado is None:
            return -1 #indica que la clave no está en el árbol
        grado=0
        if nodoBuscado.getIzq() is not None:
            grado += 1
        elif nodoBuscado.getDer() is not None:
            grado += 1
        return grado
    
    def hoja(self):
        if self.__raiz is None:
            print("Árbol vacío")
        else:
            self.__hojaRec(self.__raiz)
            
    def __hojaRec(self, nodoAct) :
        if nodoAct is not None:
            if self.gradoNodo(nodoAct.getValor() == 0):
                print(f"nodo hoja: {nodoAct.getvalor()}")
            self.__hojaRec(nodoAct.getIzq())
            self.__hojaRec(nodoAct.getDer())  
       

#Ejercicio2 - considere el TAD digrafo, formado por N vértices
#a)contruya el objeto de datos, usando matriz de adyacencia
#b) implemente un método para cargar la matriz de adyacencia
#c) implemente un método que muestre los pares de nodos que estén conectados en ambos sentidos

class digrafoSec:
    __cantNodos: int
    __matriz: list
    def __init__(self, cant):
        self.__cantNodos= cant
        self.__matriz= [[0] * cant for _ in range(cant)]
        
    def insertar(self, origen, destino, peso=1):
        if 0 <= origen < self.__cantNodos and 0 <= destino < self.__cantNodos:
            self.__matriz[origen][destino]=peso
    
    def cargarMatriz(self):
        cantAristas=input(int("ingrese la cantidad de aristas del grafo: "))
        for i in range(cantAristas):
            origen=int(input(f"Arista {i+1} : origen= "))
            destino=int(input(f"Arista {i+1} : destino= "))
            self.insertar(origen, destino)
        return self.__matriz
    
    def paresConectados(self):
        for o in range(self.__cantNodos):
            for d in range( o + 1, self.__cantNodos):
                if self.__matriz[o][d] != 0 and self.__matriz[d][o] != 0:
                    print(f"({o},{d})")
        
            


#Ejerecicio3 - considere el TAD tabla Hash, usando la política de manejo de colisiones Buckets, para una cantidad aproximada de 
# 2000 claves distribuidas en bucets de 5 claves, siendo éstas números de registros de alumnos.
#a) construya el objeto de datos
#b)calcule el tamaño de la tabla
#c)indique el comienzo del área de overflow
#d) codifique la función hash plegado
#e) implemente la operación insertar_clave(), e informe el área en la que fue insertada

class buckets:
    __M: int
    __b: int
    __tabla: list
    __contador: list
    __overflow: list
    __cantOv: int
    
    def __init__(self, cantClaves= 2000, b=5):
        self.__M= self.__obtenerPrimo(cantClaves // b)
        self.__b= b
        self.__tabla= [[None] * b for _ in range(self.__M)]
        self.__contador=[0] * self.__M
        self.__overflow= [None] * (cantClaves // 5)
        self.__cantOv= 0
        
    def __esPrimo(self, num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True
    
    def __obtenerPrimo(self, num):
        while self.__esPrimo(num):
            num += 1
        return num
    
    def hashPlegado(self, clave):
        suma=0
        while clave > 0:
            suma += clave % 1000
            clave//= 1000
        return suma % self.__M
    
    def insertar_clave(self, clave, dato):
        if self.buscar(clave) is not None:
            print("La clave ya existe")
            return False
        
        pos= self.hashPlegado(clave)
        #insertrar en el área primaria
        if self.__contador[pos] < self.__b:
            col=self.__contador[pos]
            self.__tabla[pos][col]=(clave, dato)
            self.__contador[pos] += 1
            print (f"Clave {clave} insertada en el área primaria (bucket{pos}, posición {col})")
            return True
        
        elif self.__cantOv < len(self.__overflow):
            self.__overflow[self.__cantOv]= (clave, dato)
            self.__cantOv += 1
            print(f"Clave {clave} insertada en el área de overflow (posición {self.__cantOv -1})")
            
        else:
            print("Área primaria y área de overflow llenas")
            return False