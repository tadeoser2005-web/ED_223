class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


def crearArbol():
    try:
        valor_raiz = int(input("Ingresa el valor de la raíz: "))
    except ValueError:
        print("El valor de la raíz debe ser un número entero.")
        return None

    raiz = Nodo(valor_raiz)
    nodos = [raiz]
    indice_actual = 0

    while indice_actual < len(nodos):
        nodo_actual = nodos[indice_actual]

        while True:
            opcion = input(
                f"\nNodo actual [{nodo_actual.valor}] - ¿Agregar "
                "(i)zquierdo, (d)erecho, (s)iguiente nodo o (t)erminar?: "
            ).strip().lower()

            if opcion == "i":
                if nodo_actual.izquierda is not None:
                    print("Este nodo ya tiene un hijo izquierdo.")
                    continue
                try:
                    valor = int(input("-> Valor para el hijo izquierdo: "))
                except ValueError:
                    print("El valor debe ser un número entero.")
                    continue
                nodo_actual.izquierda = Nodo(valor)
                nodos.append(nodo_actual.izquierda)
            elif opcion == "d":
                if nodo_actual.derecha is not None:
                    print("Este nodo ya tiene un hijo derecho.")
                    continue
                try:
                    valor = int(input("-> Valor para el hijo derecho: "))
                except ValueError:
                    print("El valor debe ser un número entero.")
                    continue
                nodo_actual.derecha = Nodo(valor)
                nodos.append(nodo_actual.derecha)
            elif opcion == "s":
                indice_actual += 1
                break
            elif opcion == "t":
                return raiz
            else:
                print("Opción no válida. Elige i, d, s o t.")

    return raiz


def imprimirArbol(nodo, nivel=0, prefijo="Raíz: "):
    if nodo is not None:
        print("     " * nivel + prefijo + str(nodo.valor))
        imprimirArbol(nodo.izquierda, nivel + 1, "izquierda: ")
        imprimirArbol(nodo.derecha, nivel + 1, "derecha: ")


if __name__ == "__main__":
    raiz = crearArbol()
    if raiz is not None:
        print("\nÁrbol creado:")
        imprimirArbol(raiz)
