# en python no hay variables estáticas y supuestamente las necesitamos.
#al parcial toman grafo, hashing, árbol y algún ejercicio de árbol tipo buscar un nodo, etc.
import math
class grafoSec:
    __cantNodos: int
    __matriz: list
    
    def __init__(self, cant):
        self.__cantNodos= cant
        self.__matriz= [[None] * cant for i in range(cant)]
        
#---------- insertar ---------- arista
    def insertar (self, u, v, peso=1):
        if 0 <= u < self.__cantNodos and 0 <= v < self.__cantNodos and u != v:
            self.__matriz[u][v]= peso
            self.__matriz[v][u]= peso
            
#---------- adyacente ----------
    def adyacente (self, u):
        lista=[]
        for v in range(self.__cantNodos):
            if self.__matriz[u][v] != 0:
                lista.append()
        return lista
    
#---------- recorrido en anchura ---------- retorna arreglo d con distancia mínima en aristas.
    def RAE (self, origen):
        d= [math.inf] * self.__cantNodos
        d[origen]= 0
        cola= [origen]
        
        while len(cola) > 0:
            v= cola.pop(0)
            for u in self.adyacente(v):
                if d[u] == math.inf:
                    d[u]= d[v] + 1
                    cola.append(u)
        return d
    
#---------- recorrido en profundidad ---------- retorna tiempos (d, f)
    def BEP(self):
        d= [0] * self.__cantNodos
        f= [0] * self.__cantNodos
        tiempos= [0]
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
        
#---------- camino ---------- reconstruye el camino más corto de u a v usando REA     
    def camino(self, u, v):
        d= [math.inf] * self.__cantNodos
        padre= [-1] * self.__cantNodos
        d[u]= 0
        cola= [u]
        
        while len(cola) > 0:
            act= cola.pop(0)
            if act == v:
                break
            for ad in self.adyacente(act):
                if d[ad] == math.inf:
                    d[ad]= d[act] + 1
                    padre[ad]= act
                    cola.append(ad)
                    
        if d[v] == math.inf:
            return [] #Error: v no es alcanzable desde u
        
        ruta= []
        curr= v
        while curr != -1:
            ruta.insert(0, curr)
            curr= padre[curr]
        return ruta
    
#---------- conexo ---------- 
    def conexo(self): # -> bool:
        d = self.REA(0)
        return math.inf not in d
    
#---------- aciclico ---------- evalúa si no tiene aristas hacia atrás (ignorando al padre inmediato)
    def aciclico(self):
        visitado = [False] * self.__cantNodos
        for i in range(self.__cantNodos):
            if not visitado[i]:
                if self.__tieneCiclo(i, -1, visitado):
                    return False
        return True
    
    def __tieneCiclo(self, v: int, padre: int, visitado: list):# -> bool
        visitado[v] = True
        for u in self.adyacentes(v):
            if not visitado[u]:
                if self.__tieneCiclo(u, v, visitado):
                    return True
            elif u != padre:
                return True
        return False

    def mostrar(self):
        for fila in self.__matriz:
            print(fila)