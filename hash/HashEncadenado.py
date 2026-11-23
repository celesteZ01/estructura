class nodo:
    __calve:int
    __dato: object
    __sig: object
    
    def __init__(self, clave, dato):
        self.__calve= clave
        self.__dato= dato
        self.__sig= None
        
    def getClave(self):
        return self.__calve
    def getDato(self):
        return self.__dato
    def getSig(self):
        return self.__sig
    def setSig(self, s):
        self.__sig= s
        
class hashEncadenado: #listas enlazadas
    __M:int
    __tabla: nodo
    
    def __init__(self, m):
        self.__M= m
        self.__M= [None]  * m
        
#----------- Funciones de Transformación -----------

    #División
    def __hashDivision(self, clave): #hace el calculo, devuelve el resto
        return clave % self.__M
    
    #Extracción
    def __hashExtraccion(self, clave): #toma los dos últimos dígitos
        extr= int(str(clave)[-2:])
        return extr % self.__M
    
    #Plegado
    def __hashPlegado(self, clave): #corta de atrás hacia adelante en bloques de dos dígitos
        texto= str(clave)
        suma= 0
        for i in range (len(texto), 0, -2):
            inicio= max(0, i-2)
            suma += int(texto[inicio:i])
        return suma % self.__M
    
    #Cuadrado Medio
    def __hashcuadradoMedio(self, clave): #busca el punto medio del string y toma dos dígitos centrales
        cuad= str(clave**2)
        medio= len(cuad) // 2
        centrales= int(cuad[medio-1 : medio+1])
        return centrales % self.__M
    
    #Alfanumérico
    def __hashAlfanumerico(self, clave: str, base: int =10):
        suma= 0
        for i, caracter in enumerate(clave):
            suma+= ord((caracter) * (base**(i+1)))
        return suma % self.__M
    
#----------- insertar -----------
    def insertar(self, clave:int, dato: object):
        pos= self.__hashDivision(clave)
        act= self.__tabla[pos]
        while act is not None: #controlar que la clave no esté repetida
            if act.getclave() == clave:
                print(f"La clave {clave} ya existe")
                return False
            act= act.getSig()
        #inserción a la cabeza de la lista
        nuevo= nodo(clave, dato) #se agrega uno nuevo al principio de la pos
        nuevo.setSig(self.__tabla[pos]) #la sig posición es el que antes estaba primero
        self.__tabla[pos]= nuevo #nuevo es el primero de la lista
        return True

#----------- buscar -----------
    def buscar(self, clave):
        pos= self.__hashDivision(clave)
        act= self.__tabla[pos]
        while act is not None:
            if act.getClave() == clave:
                return act.getDato()
            act= act.getSig()
        return None
    
#----------- eliminar -----------
    def eliminar(self, clave):
        pos= self.__hashDivision(clave)
        act= self.__tabla[pos]
        nodoAnt= None
        while act is not None:
            if act.getClave() == clave:
                if nodoAnt is None:            
                    self.__tabla[pos]= act.getsig() #si es el primero en la lista, asignamos el siguiente a la cabeza
                else:
                    nodoAnt.setSig(act.getSig()) #entre medio o al final
                    '''no sería mejor o es lo mismo que → nodoAnt.setSig()=act.getSig() ?'''
                return True
            nodoAnt= act
            act= act.getSig()
        return False #no está
        #return print(f"clave {clave} no encontrada") → está bien?
        
#----------- mostrar -----------
    def mostrar(self):
        for i in range (self.__M):
            print(f"[{i}]", end="") #pos
            act= self.__tabla[i]
            while act is not None:
                print(f"({act.getClave()} : {act.getDato()}) → ", end="") #porque acá end?
            print ("None") #?
            
#----------- ejemplo gráfico de mostrar  -----------
'''
Tabla Hash de tamaño M=7 (índices de 0 a 6)
claves= [20, 14, 27, 34, 18]

[0]  (14: Ana) → None
[1]  None
[2]  None
[3]  None
[4]  (18: Luis) → None
[5]  None
[6]  (34: Juan) → (27: Sofi) → (20: Lore) → None

'''
