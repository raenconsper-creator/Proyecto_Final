# Pila de historial para la plataforma
# Implementa una pila LIFO (Last-In-First-Out) para el historial de reproducción

# Machive Anderson Alexis


from catalogo_bst import NodoLineal


class PilaHistorial:
    """Pila LIFO para historial de reproducción y retroceso rápido en O(1)."""

    def __init__(self):
        self.cima = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cima is None

    def apilar(self, contenido):
        nuevo = NodoLineal(contenido)
        nuevo.siguiente = self.cima
        self.cima = nuevo
        self.tamano += 1

    def desapilar(self):
        if self.esta_vacia():
            return None
        nodo_extraido = self.cima
        self.cima = self.cima.siguiente
        nodo_extraido.siguiente = None
        self.tamano -= 1
        return nodo_extraido.contenido

    def ver_actual(self):
        if self.esta_vacia():
            return None
        return self.cima.contenido

    def mostrar(self):
        if self.esta_vacia():
            print("  (Historial vacío)")
            return
        actual = self.cima
        posicion = 1
        etiqueta = "ACTUAL"
        while actual is not None:
            print(f"  {posicion}. [{etiqueta}] {actual.contenido}")
            actual = actual.siguiente
            posicion += 1
            etiqueta = "ANTERIOR"