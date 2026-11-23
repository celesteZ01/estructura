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
        
class grafoEnc:
    __cantNodos: int
    __listas: list
    
    def __init__(self, cant):
        self.__cantNodos= cant
        self.__listas= [None] * cant
        
#---------- insertar ----------
    def __agregarEnLista(self, origen, destino, peso):
        nuevo= nodo(destino, peso)
        nuevo.setSig(self.__listas[origen])
        self.__listas[origen]= nuevo
    
    def insertar(self, u, v, peso=1):
        if 0 <= u < self.__cantNodos and 0 <= v < self.__cantNodos and u != v:
            self.__agregarEnLista(u, v, peso)
            self.__agregarEnLista(v, u, peso)
          
#---------- adyacente ----------  
    def adyacente(self, u):
        lista=[]
        act=self.__listas[u]
        while act is not None:
            lista.append(act.getVertice())
            act= act.getSig()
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

    def conexo(self) -> bool:
        d = self.REA(0)
        return math.inf not in d

    def aciclico(self) -> bool:
        visitado = [False] * self.__cantNodos
        for i in range(self.__cantNodos):
            if not visitado[i]:
                if self.__tieneCiclo(i, -1, visitado):
                    return False
        return True

    def __tieneCiclo(self, v: int, padre: int, visitado: list) -> bool:
        visitado[v] = True
        for u in self.adyacentes(v):
            if not visitado[u]:
                if self.__tieneCiclo(u, v, visitado):
                    return True
            elif u != padre:
                return True
        return False

    def mostrar(self):
        for i in range(self.__cantNodos):
            print(f"[{i}]: ", end="")
            act = self.__listas[i]
            while act is not None:
                print(f"{act.getVertice()} -> ", end="")
                act = act.getSig()
            print("None")