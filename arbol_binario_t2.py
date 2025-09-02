# archivo: arbol_binario_t2.py
# Tarea 2 – Árbol Binario de Búsqueda
# Materia: Estructura de Datos II – UAGRM

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

    def es_hoja(self) -> bool:
        return self.izq is None and self.der is None


class ArbolBinario:
    def __init__(self):
        self.raiz = None

    # --------- Métodos solicitados ---------

    def InsertarNodo(self, x: int) -> None:
        """Inserta x en el ABB (sin duplicados)."""
        if self.raiz is None:
            self.raiz = Nodo(x)
            return
        self._insertar(self.raiz, x)

    def EsVacio(self) -> bool:
        """True si el árbol no tiene nodos."""
        return self.raiz is None

    def EsHoja(self, x: int) -> bool:
        """True si el nodo con valor x existe y es hoja."""
        n = self.BuscarX(x)
        return n.es_hoja() if n else False

    def BuscarX(self, x: int):
        """Devuelve el nodo cuyo valor es x, o None."""
        actual = self.raiz
        while actual:
            if x == actual.valor:
                return actual
            actual = actual.izq if x < actual.valor else actual.der
        return None

    def InOrden(self):
        """Recorrido en-orden (izq, raíz, der)."""
        res = []

        def _in(n):
            if n is None:
                return
            _in(n.izq)
            res.append(n.valor)
            _in(n.der)

        _in(self.raiz)
        return res

    def PreOrden(self):
        """Recorrido pre-orden (raíz, izq, der)."""
        res = []

        def _pre(n):
            if n is None:
                return
            res.append(n.valor)
            _pre(n.izq)
            _pre(n.der)

        _pre(self.raiz)
        return res

    def PostOrden(self):
        """Recorrido post-orden (izq, der, raíz)."""
        res = []

        def _post(n):
            if n is None:
                return
            _post(n.izq)
            _post(n.der)
            res.append(n.valor)

        _post(self.raiz)
        return res

    # --------- Helper interno ---------
    def _insertar(self, nodo: Nodo, x: int) -> None:
        if x == nodo.valor:
            return  # evita duplicados
        if x < nodo.valor:
            if nodo.izq is None:
                nodo.izq = Nodo(x)
            else:
                self._insertar(nodo.izq, x)
        else:
            if nodo.der is None:
                nodo.der = Nodo(x)
            else:
                self._insertar(nodo.der, x)


# --------------- Prueba rápida ---------------
if __name__ == "__main__":
    arbol = ArbolBinario()
    for v in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        arbol.InsertarNodo(v)

    print("EsVacio():", arbol.EsVacio())           # False
    print("BuscarX(6):", arbol.BuscarX(6) is not None)  # True
    print("EsHoja(14):", arbol.EsHoja(14))         # False (14 tiene hijo 13)
    print("InOrden():", arbol.InOrden())           # [1,3,4,6,7,8,10,13,14]
    print("PreOrden():", arbol.PreOrden())         # [8,3,1,6,4,7,10,14,13]
    print("PostOrden():", arbol.PostOrden())       # [1,4,7,6,3,13,14,10,8]
