#implementar el objeto de dato del TAD Grafo y Digrafo
#Grafo Secuencial
class garfoSec:
    __cantNodos: int
    __matriz: list
    
    def __init__(self, cant):
        self.__cantNodos= cant
        self.__matriz=[[0] * cant for _ in range(cant)]
    #otros porque si
    def adyacente(self, u):
        lista=[]
        for v in range(self.__cantNodos):
            if self.__matriz[u][v] != 0:
                lista.append(v)
        return lista
    
    def insertar(self, u, v, p=1):
        if 0 <= u < self.__cantNodos and 0 <= v < self.__cantNodos and u != v:
                 self.__matriz[u][v]=p
                 self.__matriz[v][u]=p
            
#Grafo Encadenado
class nodoGrafo: #solo sig tiene set
    __vertice: int
    __peso: int
    __sig: object
    
    def __init__(self, v, p =1):
        self.__vertice= v
        self.__peso= p
        self.__sig= None
        
    def getVertice(self):
        return self.__vertice
    def getPeso(self):
        return self.__peso
    def getSig(self):
        return self.__sig
    def setSig(self, s):
        self.__sig= s
        
class grafoEnc:
    __cantNodos: int
    __listas: list
    
    def __init__(self, cant):
        self.__cantNodos= cant
        self.__listas= [None] *  cant
    #porque si    
    def adyacente(self, u):
        lista=[]
        act= self.__listas[u]
        while act is not None:
            lista.append(act.getVertice())
            act= act.getSig()
        return lista
    
    def __agregarEnLista(self, u, v, p):
        nuevo=nodoGrafo(v, p)
        nuevo.setSig(self.__listas[u])
        self.__listas[u]= nuevo
    
    def insertar(self, u, v, peso=1):
        if 0 <= u < self.__cantNodos and 0 <= v < self.__cantNodos and u != v  :
            self.__agregarEnLista(u, v, peso)
            self.__agregarEnLista(v, u, peso)
            
#Digrafo Secuencial
class digrafoSec:
    __cantNodos: int
    __matriz: list
    def __init__(self, cant):
        self.__cantNodos= cant
        self.__matriz= [[0] * cant for _ in range(cant)]
        
    #porquebwisbj
    def adyacente(self, u):
        lista=[]
        for v in range(self.__cantNodos):
            if self.__matriz[u][v] != 0:
                lista.append(v)
        return lista

    def insertar(self, origen, destino, p=1):
        if 0 <= origen < self.__cantNodos and 0 <= destino < self.__cantNodos:
            self.__matriz[origen][destino]= p
            
# digrafo tiene operaciones exclusivas...
    def gradoSalida(self, u):
        return len(self.adyacente(u))
    
    def gradoEntrada(self, u):
        cont=0
        for fila in range(self.__cantNodos):
            if self.__matriz[fila][u] != 0:
                cont += 1
        return cont
            
#Digrafo Encadenado
class nodoDigrafo:
    __vertice: int
    __peso: int
    __sig: object
    
    def __init__(self, v, p=1):
        self.__vertice= v
        self.__peso= p
        self.__sig= None
        
    def getVertice(self):
        return self.__vertice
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
        self.__listas= [None] *cant
        
    #xwkncdwn
    def adyacente(self, u):
        lista=[]
        act=self.__listas[u]
        while act is not None:
            lista.append(act.getVertice())
            act=act.getSig()
        return lista
    
    def insertar(self, origen, destino, peso=1):
        if 0 <= origen < self.__cantNodos and 0 <= destino < self.__cantNodos:
            nuevo= nodoDigrafo(destino, peso)
            nuevo.setSig(self.__listas[origen])
            self.__listas[origen]= nuevo
            
# digrafo tiene operaciones exclusivas...
    def gradoSalida(self, u):
        return len(self.adyacente(u))
    
    def gradoEntrada(self, u):
        cont=0
        for i in range(self.__cantNodos):
            act= self.__listas[i]
            while act is not None:
                if act.getVertice() == u:
                    cont += 1
                act= act.getSig()
        return cont
    
    def nodoFuente(self, u):
        return self.gradoSalida(u) > 0 and self.gradoEntrada(u) == 0
    
    def nodosumidero(self, u):
        return self.gradoEntrada(u) > 0 and self.gradoSalida(u) == 0
    
# recorrido en anchura es el mismo para todos
import math
def RAE(self, origen):
    d=[math.inf] * self.__cantNodos
    d[origen]=0
    cola=[origen]
    while len(cola) > 0:
        v= cola.pop(0)
        for u in self.adyacente(v):
            if d[u] == math.inf:
                d[u] = d[v] + 1
                cola.append(u)
    return d

# recorrido en profundidad es el mismo para todos
def BEP (self):
    d= [0] * self.__cantNodos
    f= [0] * self.__cantNodos
    tiempos=[0]
    for s in range(self.__cantNodos):
        if d[s] == 0:
            self.__bepVisita(s, d, f, tiempos)
    return d, f
def __bepVisita(self, s: int, d: list, f: list, tiempo: list):
    tiempo[0] += 1
    d[s]= tiempo[0]
    for u in self.adyacente(s):
        if d[u] == 0:
            self.__bepVisita(u, d, f, tiempo)
    tiempo[0] += 1
    f[s]= tiempo[0]
            