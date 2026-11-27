# Ejercicio 1:  Considere trabajar con el TAD árbol binario de búsqueda.
# a)Defina el objeto de datos.
# b)Especifique e implemente la operación que imprima todos los nodos que se encuentran en un nivel n ingresado por teclado. (Considere el Nivel de la raiz 1)

class nodo: 
    __valor: int
    __izq: object
    __der: object
    
    def __init__(self, v):
        self.__valor= v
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
        self.__raiz= None
    
    #Especificación
        #Nombre/Sintáxis: nivelNodo(A, n)
        #Entrada: un arbol binario y un numero entero ingresado por teclado
        #Precondición: que el árbol no esté vacío y el numero ingresado sea mayor o igual a 1
        #Salida: muestra por pantalla los valores de todos los nodos que se encuentran al nivel n
    def nivelNodo(self, n):
        if self.__raiz is None:
            print("Árbol vacío")
        elif n < 1:
            print("Nivel no válido")
        else:
            nivR=1
            self.__nivelNodoRec(self.__raiz, n, nivR)
    
    def __nivelNodoRec(self, nodoAct, n, nivelAct):
        if nodoAct is not None:
            if nivelAct == n: #llega al nivel
                print(nodoAct.getValor())
            else:
                #baja por izquierda, suamndo 1 al nivel
                self.__nivelNodoRec(nodoAct.getIzq(), n, nivelAct + 1)
                #baja por derecha, sumando 1 al nivel
                self.__nivelNodoRec(nodoAct.getDer(), n, nivelAct + 1)
        
if __name__ == "__main__":
    arbol= abb()
    nivel= int(input("Ingrese el nivel del nodo: "))
    arbol.nivelNodo(nivel)
        


# Ejercicio 2: Considere trabajar con el TAD hashing, con la política de manejo de colisiones: Encadenamiento.
# d.	Defina el objeto de datos, considerando aproximadamente 1000 claves.
# e.	Implemente la función hash a usar.
# f.	Especifique e implemente la operación Buscar_clave y muestre la cantidad de intentos en que la encontró.

class nodo:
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
        
class HashEncadenado:
    __M: int
    __tabla: list
    
    def __init__(self, cantClaves=1000):
        self.__M= self.__obtenerPrimo(cantClaves)
        self.__tabla=[None] * self.__M
        
    def __esPrimo(self, num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) +1): #divide num por todos los num de i desde dos hasta la raíz cuad del num
            if num % i == 0: #si da resultado redondo, no es primo
                return False
        return True #termina el ciclo del for y ningún num lo dividió de forma exacta entonces es primo
    
    def __obtenerPrimo(self, num):
        while not self.__esPrimo(num): #siempre que de falso le suma 1 a num
            num += 1
        return num
    
    def __FuncionCuadradoMedio(self, clave):
        cuad= str(clave ** 2)
        if len(cuad) < 2:
            centrales= int(cuad)
        else:
            medio= len(cuad) // 2
            centrales= int(cuad[medio-1 : medio+1])
        return centrales % self.__M
    
    #Especificación
    #Nombre: buscar_clave(H, clave)
    #Entrada: una tabla hash con resolución de colisiones por encadenamiento y una clave entera a buscar
    #Precondición: la tabla hash debe estar creada e inicializada
    #Salida: si la clave se encuentra, muestra por pantalla la cantidad de intentos realizados y retorna el dato asociado a dicha clave, si no se encuentra, muestra por pantalla que no fue encontrada junto con los intentos realizados y retorna none
    def buscar_clave(self, clave):
        pos= self.__FuncionCuadradoMedio(clave)
        act= self.__tabla[pos]
        cont=0
        while act is not None:
            cont +=1
            if act.getClave() == clave:
                print(f"Cantidad de intentos: {cont}")
                return act.getDato()
            act=act.getSig()
        print(f"No se encontró {clave}. \n intentos: {cont}")
        return None
           


# Ejercicio 3: : Considere el TAD digrafo, formado por N vértices.
# b)	Defina  el objeto de datos.
# c)	Iimplemente la operación que genere la Matriz de  Adyacencia.

class digrafoSec:
    __cantNodos: int
    __matriz: list
    
    def __init__(self, cant):
        self.__cantNodos= cant
        self.__matriz= [[0] * cant for i in range(cant)]
        
    def adyacente(self, u):
        lista=[]
        for v in range(self.__cantNodos):
            if self.__matriz[v][u] != 0: #u → origen  v → destino
                lista.append(v)
        return lista
            
    def insertar(self, origen, destino, peso=1):
        if 0 <= origen < self.__cantNodos and 0 <= destino < self.__cantNodos:
            self.__matriz[origen][destino]= peso
            
    def generarMatriz(self):
        cantAristas= int(input("Ingrese la cantidad de aristas del digrafo. "))
        for i in range(cantAristas):
            origen=int(input(f"Arista {i+1} - Vértice origen: "))
            destino=int(input(f"Arista {i +1} - Vértice destino: "))
            self.insertar(origen, destino)
        return self.__matriz
    
    def mostrar(self):
        for fila in self.__matriz:
            print(fila)