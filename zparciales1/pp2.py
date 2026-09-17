#Ejercicio1: Concidere el TAD cola, representacion encadenada.
#Construya el objeto de datos e implemente solo las operaciones insertar_elem() y suprimir_elem(). 
'''
class nodo:
    __elem: object
    __sig: object
    
    def __init__ (self, elem):
        self.__elem= elem
        self.__sig= None
    
    def getElem(self):
        return self.__elem
    
    def getSig(self):
        return self.__sig
    
    def setElem(self, elem):
        self.__elem= elem
        
    def setSig(self, sig):
        self.__sig= sig
        
class colaEncadenada:
    __inicio: nodo
    __final: nodo
    __cant: int
    
    def __init__ (self):
        self.__inicio= None
        self.__final= None
        self.__cant= 0
        
    def colaVacia(self):
        return self.__cant == 0
    
    def insertar_elem(self, unElem):
        nuevo= nodo(unElem)
        if self.colaVacia():
           self.__inicio= nuevo
        else:
            self.__final.setSig(nuevo)
        self.__final=nuevo
        self.__cant += 1 
    
    def suprimir_elem(self):
        if not self.colaVacia():
            unElem=self.__inicio.getElem()
            self.__inicio= self.__inicio.getSig()
            self.__cant -= 1
            if self.__inicio == None: #si se saca el único elemento que había
                self.__final= None
            return unElem
        else:
            print("Cola vacía.")
            return None
''' 
        
#Ejercicio2: construya un algoritmo que permita checar la correcta aparición en operaciones
#aritméticas teniendo en cuenta que el primer parentesis abierto es el último en cerrarse.
#Elija el TAD apropiado y construya el objeto de dato
#Especifique e implemente la operación suprimir_elem()
#Se utiliza el TAD pila debido a su comportamiento LIFO (primero en entrar, último en salir).
#Se opta por representación enlazada debido a que no se sabe con exactitud la cantidad de paretesis.
'''
class nodo:
    __elem: object
    __sig: object
    
    def __init__(self, elem):
        self.__elem= elem
        self.__sig= None
        
    def getElem(self):
        return self.__elem
    
    def getSig(self):
        return self.__sig
    
    def setElem(self, elem):
        self.__elem= elem
        
    def setSig(self, sig):
        self.__sig= sig
        
class pilaEnlazada:
    __tope: nodo
    __cant: int
    
    def __init__(self):
        self.__tope=None
        self.__cant=0
        
    def vacia(self):
        return self.__cant == 0
    
    def insertar(self, unElem):
        nuevo=nodo(unElem) #acá crea un nuevo objeto de tipo nodo y (el valor que se le dio)
        nuevo.setSig(self.__tope) #el nuevo nodo debe enlazar su puntero 'sig' con el tope
        self.__tope= nuevo #acá el tope es el nuevo elemento ingresado
        self.__cant += 1 #acá se incrementa en uno la cantidad de elementos de la estructura
        
    def suprimir(self):
        if not self.vacia(): #verifica que la lista no esté vacía
            unElem= self.__tope.getElem() #crea una variable local y le asigna lo que hay en el tope
            self.__tope= self.__tope.getSig()# al tope le asigna el elemento siguiente
            self.__cant -= 1 #decrementa el tamaño
            return unElem
        else:
            print("Lista vacía.")
            return None
        
def parentesis(exp:str):
    pila=pilaEnlazada()
    for i in exp:
        if i == "(":
            pila.insertar(i)
        elif i == ")":
            if pila.vacia(): #esto no lo entiendo
                return False
            pila.suprimir()
    #tampoco entiendo
    return pila.vacia()

exp_correcta="((a+b)*(c-d))"
exp_inc="((a+b*c)"
print(parentesis(exp_correcta)) #True
print(parentesis(exp_inc)) #False
'''

#Ejercicio 3: Considere trabajar con el Tad Lista, representacion enlazada dinamica, procesada por el contenido
#a)contruya el objeto de dato e implemete la oprecion elemento_anterior().

class nodo:
    __elem:object
    __sig:object
    
    def __init__(self, elem):
        self.__elem= elem
        self.__sig= None
        
    def getElem(self):
        return self.__elem
    
    def getSig(self):
        return self.__sig
    
    def setElem(self, elem):
        self.__elem= elem
        
    def setSig(self, sig):
        self.__sig= sig
        
class listaEnlazada:
    __cabeza: nodo
    __cant: int
    
    def __init__(self):
        self.__cabeza= None
        self.__cant= 0
        
    def elemento_anterior(self, elem: int):
        actual= self.__cabeza
        anterior= None
        #corta si se termina la lista o si el elem actual ya es mayor al buscado.
        while actual is not None and actual.getElem() < elem:
            anterior=actual
            actual=actual.getSig()
        
        #verificar si realmente fue encontrado
        if actual is not None and actual.getElem() == elem:
            if anterior is not None:
                return anterior.getElem() #tiene un elemento atrás: devuelve su valor
            else:
                return None #era el primero de la lista, no tiene anterior
        else:
            return None #no estaba en la lista
        
    def elemento_siguiente(self, elem: int):
        actual = self.__cabeza

        # Avanza mientras haya nodos y sean menores al buscado
        while actual is not None and actual.getElem() < elem:
            actual = actual.getSig()

        # Si lo encontramos en la lista
        if actual is not None and actual.getElem() == elem:
            sig_nodo = actual.getSig()
            if sig_nodo is not None:
                return (
                    sig_nodo.getElem()
                )  # Retorna el valor del que está adelante
            else:
                return None  # Era el último nodo de la lista
        else:
            return None  # El elemento ni siquiera estaba en la lista