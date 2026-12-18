# Cola de reproducción para la plataforma
# Implementa una cola FIFO (First-In-First-Out) para la lista de reproducción "Up-Next".

# Sandro Medina

from catalogo_bst import NodoLineal


class ColaReproduccion:
    """Cola FIFO (Up-Next) con punteros frente y final en O(1)."""

    def __init__(self):
        self.frente = None
        self.final = None
        self.tamano = 0

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, contenido):
        nuevo = NodoLineal(contenido)
        if self.final is None:
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamano += 1

    def desencolar(self):
        if self.esta_vacia():
            return None
        nodo_extraido = self.frente
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        nodo_extraido.siguiente = None
        self.tamano -= 1
        return nodo_extraido.contenido

    def ver_siguiente(self):
        if self.esta_vacia():
            return None
        return self.frente.contenido

    def mostrar(self):
        if self.esta_vacia():
            print("  (Cola Up-Next vacía)")
            return
        actual = self.frente
        posicion = 1
        while actual is not None:
            print(f"  {posicion}. {actual.contenido}")
            actual = actual.siguiente
            posicion += 1