import math
class digrafoSec:
    __cantNodos: int
    __matriz: list
    
    def __init__(self, cant):
        self.__cantNodos= cant
        self.__matriz= [[None] * cant for i in range(cant)]
        
#---------- insertar ---------- arco
    def insertar (self, origen, destino, peso=1):
        if 0 <= origen < self.__cantNodos and 0 <= destino < self.__cantNodos:
            self.__matriz[origen][destino]= peso
            
#---------- adyacente ----------
    def adyacente(self, u):
        lista=[]
        for v in range (self.__cantNodos):
            if self.__matriz[u][v] != 0:
                lista.append(v)
        return lista
    
#---------- operacione exclusivas de digrafo ----------
    def gradoSalida(self, u):
        return len(self.adyacente(u))
    
    def gradoEntrada(self, u):
        cont=0
        for fila in range(self.__cantNodos):
            if self.__matriz[fila][u] != 0:
                cont += 1
        return cont
    
    def nodoFuente(self, u): #evalúa si u es nodo fuente (gradoSalida > 0 y  gradoEntrada == 0)
        return self.gradoSalida(u) > 0 and self.gradoEntrada(u) == 0
    
    def nodoSumidero(self, u): #evalúa si u es nodo sumidero (al revés q el anterior)
        return self.gradoEntrada(u) > 0 and self.gradoSalida(u) == 0

#---------- recorrido en anchura ---------- retorna arreglo d con distancia mínima en aristas.
    def REA(self, origen: int) -> list:
        d = [math.inf] * self.__cantNodos
        d[origen] = 0
        cola = [origen]

        while len(cola) > 0:
            v = cola.pop(0)
            for u in self.adyacentes(v):
                if d[u] == math.inf:
                    d[u] = d[v] + 1
                    cola.append(u)
        return d

#---------- recorrido en profundidad ---------- retorna tiempos (d, f)
    def BEP(self) -> tuple:
        d = [0] * self.__cantNodos
        f = [0] * self.__cantNodos
        tiempo = [0]

        for s in range(self.__cantNodos):
            if d[s] == 0:
                self.__bepVisita(s, d, f, tiempo)
        return d, f

    def __bepVisita(self, s: int, d: list, f: list, tiempo: list):
        tiempo[0] += 1
        d[s] = tiempo[0]
        for u in self.adyacentes(s):
            if d[u] == 0:
                self.__bepVisita(u, d, f, tiempo)
        tiempo[0] += 1
        f[s] = tiempo[0]
    
    def camino(self, u: int, v: int) -> list:
        d = [math.inf] * self.__cantNodos
        padre = [-1] * self.__cantNodos
        d[u] = 0
        cola = [u]

        while len(cola) > 0:
            act = cola.pop(0)
            if act == v:
                break
            for ady in self.adyacentes(act):
                if d[ady] == math.inf:
                    d[ady] = d[act] + 1
                    padre[ady] = act
                    cola.append(ady)

        if d[v] == math.inf:
            return []

        ruta = []
        curr = v
        while curr != -1:
            ruta.insert(0, curr)
            curr = padre[curr]
        return ruta
    
#---------- fuerte conexo ---------- todos los nodos deben poder llegar a todos los demás
    def fuerteConexo(self):
        for i in range(self.__cantNodos):
            if math.inf in self.REA(i):
                return False
        return True

#---------- simple conexo ---------- para todo par(u, v) existe camino (u → v) OOOOOO (v → u)
    def simpleConexo(self):
        dist=[self.REA(i) for i in range(self.__cantNodos)]
        for u in range(self.__cantNodos):
            for v in range(u+1, self.__cantNodos):
                if dist[u][v] == math.inf and dist[v][u] == math.inf:
                    return False
        return True
    
#---------- aciclico ---------- detecta aristas hacia atrás
    def aciclico(self):
        estado=[0] * self.__cantNodos #0 → no visitado, 1 → en proceso, 2 → terminado
        for i in range(self.__cantNodos):
            if estado[i] == 0:
                if self.__cicloDir(i, estado):
                    return False
        return True
    
    def __cicloDir(self, v, est):
        est[v]= 1
        for u in self.adyacente(v):
            if est[u] == 1:
                return True #arista hacia atrás... hay ciclo
            elif est[u] == 0 and self.__cicloDir(u, est):
                return True
            else:
                return False
        est[v]= 2
    
    def mostrar(self):
        for fila in self.__matriz:
            print(fila)
        