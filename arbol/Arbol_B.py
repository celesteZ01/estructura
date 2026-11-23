class nodoB:
  __orden: int
  __claves: list
  __hijos: list
  __esHoja: bool
  
  def __init__(self, orden: int, hoja:bool= True): #se inicializa en true por ser la única
    self.__orden= orden #M...ej M es de orden 3 (cap max de caminos)
    self.__claves= [] #puede tener M-1 claves, 2 (puede almacenar dos valores distintos)
    self.__hijos= [] #puede tener 3 hijos (3 punteros a distintos nodos, menores, entre medio y mayores)
    self.__esHoja= hoja #si es verd es porque no tiene hijos, es el piso de abajo de todos.
    
  def getOrden(self):
    return self.__orden
    
  def getClaves(self): #devuelve lista
    return self.__claves
  def setClaves(self, nuevaClave:list):
    self.__claves=nuevaClave
    
  def getHijos(self):
    return self.__hijos
  def setHijos(self, nuevoHijo:list):
    self.__hijos= nuevoHijo
    
  def getHoja(self):
    return self.__esHoja
  def setHoja(self, h:bool):
    self.__esHoja= h

# métodos auxiliares
  def cantClaves(self):
    return len(self.__claves)
  def cantHijos(self):
    return len(self.__hijos)
  
class ArbolB:
  __raiz: nodoB #nodo que está encima de to
  __capacidad: int 
  
  def __init__(self, cap):
    self.__capacidad= cap
    self.__raiz= nodoB(cap, esHoja=True)
    
  def insertar(self, clave:int):
    raiz= self.__raiz
    # si la raíz se llena (alcanza M -1 claves), explota hacia arriba
    if raiz.cantClaves() == self.__capacidad -1:
      #1. creamos la nueva raíz
      nuevaRaiz= nodoB(self.__capacidad, esHoja= False) #no entiendo eso de esHoja
      #2. la vieja raíz pasa a ser el primer hijo de la nueva raíz
      nuevaRaiz.getHijos().append(self.__raiz)
      #3. dividimos la raíz vieja (el hijo 0)
      self.__dividirHijo(nuevaRaiz, 0)
      #4.el puntero de la raiz del árbol se actualiza
      self.__raiz=nuevaRaiz
      #5. se inserta en el nodo adecuado
      self.__insertarNoLleno(self.__raiz, clave)
    else:
      self.__insertarNoLleno(raiz,clave)
  
#como los atr son privados, los metodos son con encapsulamiento
  def __dividirHijo(self, padre: nodoB, indiceHijo: int):
    hijosPadre= padre.getHijos()
    clavesPadre= padre.getClaves()
    hijoLleno= hijosPadre[indiceHijo]
    nuevoHermano= nodoB(self.__capacidad, esHoja=hijoLleno.getHoja())
    t= (self.__capacidad -1)//2
    clavesHijoLleno= hijoLleno.getClaves()
    claveMedio= clavesHijoLleno[t] 
       
# Repartimos claves usando setClaves
    nuevoHermano.setClaves(clavesHijoLleno[t + 1 :])
    hijoLleno.setClaves(clavesHijoLleno[:t])
    
# Repartimos hijos si no es hoja usando setHijos
    if not hijoLleno.getHoja():
      hijosHijoLleno = hijoLleno.getHijos()
      nuevoHermano.setHijos(hijosHijoLleno[t + 1 :])
      hijoLleno.setHijos(hijosHijoLleno[: t + 1])
      
# Enganchamos el nuevo hermano y la clave ascendida en el padre
    hijosPadre.insert(indiceHijo + 1, nuevoHermano)
    clavesPadre.insert(indiceHijo, claveMedio)
    
  def __insertarNoLleno(self, nodoAct: nodoB, clave: int):
    claves= nodoAct.getClaves()
    i=len(claves)-1 
    if nodoAct.getHoja():
      claves.append(0)
      while i >= 0 and clave < claves[i]:
        claves[i +1]= claves[i]
        i -=1
      claves[i+1]= clave
    else:
      while i >= 0 and clave < claves[i]:
        i -= 1
      i+=1
      hijo= nodoAct.getHijos()[i]
      if hijo.cantClaves() == self.__capacidad -1:
        self.__dividirHijo(nodoAct, i)
        if clave > nodoAct.getClaves()[i]:
          i+=1
      self.__insertarNoLleno(nodoAct.getHijos()[i], clave) 
      
# -------------------- BÚSQUEDA --------------------
  def buscar(self, clave: int) -> bool:
    return self.__buscarRec(self.__raiz, clave)

  def __buscarRec(self, nodoAct: nodoB, clave: int) -> bool:
    claves = nodoAct.getClaves()
    i = 0
        
    # 1. Avanzamos mientras la clave buscada sea mayor que las claves del nodo
    while i < len(claves) and clave > claves[i]:
        i += 1

    # 2. Si encontramos la clave exacta en este casillero
    if i < len(claves) and claves[i] == clave:
        return True

    # 3. Si no la encontramos y ya estamos en el piso de abajo de todo (hoja)
    if nodoAct.getHoja():
        return False

    # 4. Si no es hoja, bajamos recursivamente por el hijo que le corresponde
    return self.__buscarRec(nodoAct.getHijos()[i], clave)
      
# -------------------- RECORRIDO IN-ORDEN --------------------
  def inOrden(self):
    self.__inOrdenRec(self.__raiz)
    print()

  def __inOrdenRec(self, nodoAct: nodoB):
    if nodoAct is not None:
      claves = nodoAct.getClaves()
      hijos = nodoAct.getHijos()
      esHoja = nodoAct.getHoja()

      # Recorremos cada clave intercalando su hijo izquierdo
      for i in range(len(claves)):
        if not esHoja:
          self.__inOrdenRec(hijos[i])
          print(claves[i], end=" ")

      # Al final de la lista de claves, procesamos al último hijo (extrema derecha)
        if not esHoja:
          self.__inOrdenRec(hijos[len(claves)])
      
# -------------------- ALTURA --------------------
  def altura(self) -> int:
    if self.__raiz is None:
      return 0
        
    nivel = 0
    actual = self.__raiz
        
    while actual is not None:
      nivel += 1
      if actual.getHoja():
        break
      # Descendemos siempre por el primer camino
      actual = actual.getHijos()[0]
            
    return nivel