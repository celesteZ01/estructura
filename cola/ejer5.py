import random
from ejer4_Array import ColaSecuencial
class trabajo():
    __tiempoRestante: int
    __tiempoLlegada: int
    
    def __init__(self, tiempoProceso, tiempoLlegada):
        self.__tiempoRestante= tiempoProceso
        self.__tiempoLlegada= tiempoLlegada
    
    def getTiempoRestante(self):
        return self.__tiempoRestante 
    
    def getTiempoLlegada(self):
        return self.__tiempoLlegada
    #resta el tiempo procesado por la impresora
    def procesar (self, tiempo):
        self.__tiempoRestante -= tiempo
        
def simularImpresora():
    tiempoTotal= 60
    tiempo_maxImp= 5
    
    cola= ColaSecuencial(dim=50)
    
    trabajosCompletados= 0
    tiempoEsperaTotal= 0
    
    #bucle que avanza cada 5min
    for tiempo in range(0, tiempoTotal, 5):
        #llega un nuevo trabajo cada 5min y se le asigna un tiempo aleatorio
        tiempoProceso= random.randint(1, 15)
        nuevoTrabajo= trabajo(tiempoProceso, tiempo)
        cola.encolar(nuevoTrabajo)
        
        #la impresora procesa el primer trabajo de la cola
        if not cola.colaVacia():
            trabajoActual= cola.desencolar()
            #evalua si termina o si regresa a la cola 
            if trabajoActual.getTiempoRestante() <= 5:   #si le basta con 5min, se termina y se calcula el tiempo de espera.
                tiempoEspera=
                        