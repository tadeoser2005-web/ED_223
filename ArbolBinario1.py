class Nodo:
    def __init__(self,valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


raiz = Nodo(1)
raiz.izquierda = Nodo(2)
raiz.derecha = Nodo(3)

raiz.izquierda.izquierda = Nodo(4)
raiz.izquierda.izquierda.izquierda = Nodo(7)
raiz.izquierda.izquierda.derecha = Nodo(8)

raiz.izquierda.derecha = Nodo(5)
raiz.izquierda.derecha.derecha = Nodo(9)

raiz.derecha.derecha = Nodo(6)
raiz.derecha.derecha.derecha = Nodo(10)
raiz.derecha.derecha.derecha.derecha = Nodo(12)
raiz.derecha.derecha.derecha.izquierda = Nodo(11)


def imprimirArbol(nodo,nivel=0,prefijo="Raiz"):
    if nodo is not None:
        print("     " * nivel  + prefijo + str(nodo.valor))
        imprimirArbol(nodo.izquierda,nivel + 1, "izquierda: ")
        imprimirArbol(nodo.derecha,nivel + 1, "derecha: ")

imprimirArbol(raiz)
#hoa