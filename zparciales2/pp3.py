# # EJERCICIO 1: Considere el TAD Árbol AVL.
# # a) Defina el objeto de datos (incluyendo el atributo correspondiente al factor de equilibrio / balance).
# # b) Especifique e implemente la operación que imprima todos los descendientes
# #    terminales (nodos hoja) del subárbol cuya raíz es un nodo ingresado previamente por teclado.

# class nodo:
#     __valor: int
#     __izq: object
#     __der: object
#     __bal: int
    
#     def __init__(self, v):
#         self.__valor= v
#         self.__izq= None
#         self.__der= None
#         self.__bal= 0
        
#     def getValor(self):
#         return self.__valor
#     def getIzq(self):
#         return self.__izq
#     def getDer(self):
#         return self.__der
#     def setValor(self, v):
#         self.__valor= v
#     def setIzq(self, i):
#         self.__izq= i
#     def setDer(self, d):
#         self.__der= d
#     def setBal(self, bal):
#         self.__bal= bal
    
# class AVL:
#     __raiz: nodo
    
#     def __init__(self):
#         self.__raiz= None
    
#     # Nombre/Sintaxis: nodoHoja
#     # Entrada: un árbol AVL y un valor
#     # Precondición: que el arbol esté creado e inicializado
#     # Salida:
#     def nodoHoja(self, valor):
#         nodoBuscado= self.__obtenerNodo(self.__raiz, valor)
#         if nodoBuscado is not None:
#             return nodoBuscado.getIzq() is None and nodoBuscado.getDer() is None
#         return False
    
#     def __obtenerNodo(self, nodoAct, valor):
#         if nodoAct is None or nodoAct.getValor() == valor:
#             return nodoAct
#         if valor < nodoAct.getValor():
#             return self.__obtenerNodo(nodoAct.getIzq(), valor)
#         else:
#             return self.__obtenerNodo(nodoAct.getDer(), valor)
   
    
    




# EJERCICIO 2: Considere el TAD Grafo no dirigido, formado por N vértices.
# a) Construya el objeto de datos, eligiendo y justificando brevemente la
#    representación (secuencial o enlazada) más adecuada para optimizar la operación indicada en el inciso b).
# b) Especifique e implemente la operación que muestre todos los vértices
#    adyacentes a un vértice u ingresado por teclado, y además indique su grado.



# EJERCICIO 3:Considere trabajar con el TAD Tabla Hash, usando la política de manejo de
# colisiones Direccionamiento Abierto, para una cantidad aproximada de 500
# claves, siendo éstas números de Documento Nacional de Identidad (DNI).
# a) Construya el objeto de datos.
# b) Codifique la función hash Extracción.
# c) Especifique e implemente la operación insertar_clave(), trabajando con la
#    secuencia de prueba lineal.


# --- Inciso a) Objeto de datos ---


# --- Inciso b) Función hash Extracción ---


# --- Inciso c) Especificación e implementación de insertar_clave() ---
# Especificación:
# Nombre/Sintaxis:
# Entrada:
# Precondición:
# Salida: