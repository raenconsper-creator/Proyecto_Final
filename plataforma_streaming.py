
# Plataforma de Streaming
# Coordina Catálogo (BST), Cola (FIFO) e Historial (LIFO).

# Rafael Enrique Constanzo


from catalogo_bst import CatalogoBST, Contenido
from cola_reproduccion import ColaReproduccion
from pila_historial import PilaHistorial


class PlataformaStreaming:
    """Coordina Catálogo (BST), Cola (FIFO) e Historial (LIFO)."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.catalogo = CatalogoBST()
        self.cola = ColaReproduccion()
        self.historial = PilaHistorial()

    def registrar_contenido(self, id_contenido, titulo, genero, duracion, calificacion):
        item = Contenido(id_contenido, titulo, genero, duracion, calificacion)
        return self.catalogo.insertar(item)

    def buscar_contenido(self, titulo):
        return self.catalogo.buscar_por_titulo(titulo)

    def encolar_por_titulo(self, titulo):
        contenido = self.catalogo.buscar_por_titulo(titulo)
        if contenido is None:
            return None
        self.cola.encolar(contenido)
        return contenido

    def reproducir_siguiente(self):
        contenido = self.cola.desencolar()
        if contenido is None:
            return None
        self.historial.apilar(contenido)
        return contenido

    def volver_anterior(self):
        actual = self.historial.desapilar()
        if actual is None:
            return None
        return self.historial.ver_actual()

    def mostrar_catalogo_alfabetico(self):
        print(f"\n--- Catálogo Alfabético (In-Orden) | {self.nombre} ---")
        self.catalogo.obtener_in_orden().mostrar()

    def mostrar_top_calificados(self):
        print(f"\n--- Top Mejor Calificados (Insertion Sort) | {self.nombre} ---")
        self.catalogo.obtener_top_calificados().mostrar()

    def mostrar_cola(self):
        print("\n--- Lista de Reproducción (Cola FIFO / Up-Next) ---")
        self.cola.mostrar()

    def mostrar_historial(self):
        print("\n--- Historial de Visualización (Pila LIFO) ---")
        self.historial.mostrar()