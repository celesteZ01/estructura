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
        
#---------- insertar ---------
    def insertar(self, origen, destino, peso=1):
        if 0 <= origen < self.__cantNodos and 0 <= destino < self.__cantNodos:
            nuevo= nodo(destino, peso)
            nuevo.setSig(self.__listas[origen])
            self.__listas[origen]=nuevo
            
#---------- adyacente ---------
    def adyacente(self, u):
        lista= []
        act= self.__listas[u]
        while act is not None:
            lista.append(act.getVertice())
            act= act.setSig()
        return lista
    
#---------- operacione exclusivas de digrafo ----------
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
    
    def nodoSumidero(self, u):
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
        
#---------- aciclico ----------
    def mostrar(self):
        for i in range(self.__cantNodos):
            print(f"[{i}]: ", end="")
            act= self.__listas[i]
            while act is not None:
                print(f"{act.getVertice()} → ", end="")
                act= act.getSig()
            print("None")