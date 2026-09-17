class nodo:
  __elem: object
  __sig: object

  def __init__(self, elem):
    self.__elem = elem
    self.__sig = None

  def getElem(self):
    return self.__elem

  def getSig(self):
    return self.__sig

  def setElem(self, elem):
    self.__elem = elem

  def setSig(self, sig):
    self.__sig = sig


class pilaEnlazada:
  __tope: nodo
  __cant: int

  def __init__(self):
    self.__tope = None
    self.__cant = 0

  def vacia(self):
    return self.__cant == 0

  def insertar(self, unElem):
    nuevo = nodo(unElem)
    nuevo.setSig(self.__tope)
    self.__tope = nuevo
    self.__cant += 1

  def suprimir(self):
    if not self.vacia():
      unElem = self.__tope.getElem()
      self.__tope = self.__tope.getSig()
      self.__cant -= 1
      return unElem
    else:
      print("Pila vacía")
      return None


class convertidorBinario:
  __num: int
  __pila: pilaEnlazada

  def __init__(self, numero):
    self.__num = numero
    self.__pila = pilaEnlazada()  # Instancia la pila

  def convertir(self):
    n = self.__num
    if n == 0:
      self.__pila.insertar(0)
    while n > 0:
      resto = n % 2
      self.__pila.insertar(resto)
      n = n // 2

  def mostrar(self):
    print(f"El número ingresado: {self.__num} en binario es: ", end="") #end indica que no salte la linea
    while not self.__pila.vacia():
      print(self.__pila.suprimir(), end="")
    print()  # Salto de línea al final


if __name__ == "__main__":
  numero = int(input("Ingrese un número decimal: "))
  conv = convertidorBinario(numero)
  conv.convertir()
  conv.mostrar()