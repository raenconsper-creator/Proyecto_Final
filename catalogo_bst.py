
# Catalogo de contenido para la plataforma
# Almacena todos los titulos en un Árbol Binario de Búsqueda (BST) indexado por título.

# Sandro Medina

class Contenido:
    def __init__(self, id_contenido, titulo, genero, duracion, calificacion):
        self.id = id_contenido
        self.titulo = titulo
        self.genero = genero
        self.duracion = duracion
        self.calificacion = float(calificacion)

    def __str__(self):
        return (
            f"[{self.id}] {self.titulo} | {self.genero} | "
            f"{self.duracion} min | ★ {self.calificacion:.1f}"
        )


class NodoBST:
    def __init__(self, contenido):
        self.contenido = contenido
        self.izquierda = None
        self.derecha = None


class NodoLineal:
    def __init__(self, contenido):
        self.contenido = contenido
        self.siguiente = None


class ListaContenidos:
    """Lista enlazada simple auxiliar (sin usar list de Python)."""

    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cabeza is None

    def agregar_final(self, contenido):
        nuevo = NodoLineal(contenido)
        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamano += 1

    def ordenar_por_calificacion_desc(self):
        """Insertion Sort in-place reencadenando punteros (mayor a menor)."""
        if self.cabeza is None or self.cabeza.siguiente is None:
            return

        ordenada = None
        actual = self.cabeza

        while actual is not None:
            siguiente = actual.siguiente
            actual.siguiente = None
            ordenada = self._insertar_en_ordenada(ordenada, actual)
            actual = siguiente

        self.cabeza = ordenada

        # Actualizar puntero cola tras reencadenar
        cursor = self.cabeza
        while cursor is not None and cursor.siguiente is not None:
            cursor = cursor.siguiente
        self.cola = cursor

    def _insertar_en_ordenada(self, cabeza_ord, nodo):
        if (
            cabeza_ord is None
            or nodo.contenido.calificacion > cabeza_ord.contenido.calificacion
        ):
            nodo.siguiente = cabeza_ord
            return nodo

        actual = cabeza_ord
        while (
            actual.siguiente is not None
            and actual.siguiente.contenido.calificacion >= nodo.contenido.calificacion
        ):
            actual = actual.siguiente

        nodo.siguiente = actual.siguiente
        actual.siguiente = nodo
        return cabeza_ord

    def mostrar(self):
        if self.esta_vacia():
            print("  (Vacía)")
            return
        actual = self.cabeza
        indice = 1
        while actual is not None:
            print(f"  {indice}. {actual.contenido}")
            actual = actual.siguiente
            indice += 1


class CatalogoBST:
    """Árbol Binario de Búsqueda indexado por título (insensible a mayúsculas)."""

    def __init__(self):
        self.raiz = None
        self.cantidad = 0

    def insertar(self, contenido):
        self.raiz, insertado = self._insertar_rec(self.raiz, contenido)
        if insertado:
            self.cantidad += 1
        return insertado

    def _insertar_rec(self, nodo, contenido):
        if nodo is None:
            return NodoBST(contenido), True

        clave_nueva = contenido.titulo.strip().lower()
        clave_actual = nodo.contenido.titulo.strip().lower()

        if clave_nueva < clave_actual:
            nodo.izquierda, ok = self._insertar_rec(nodo.izquierda, contenido)
            return nodo, ok
        if clave_nueva > clave_actual:
            nodo.derecha, ok = self._insertar_rec(nodo.derecha, contenido)
            return nodo, ok
        return nodo, False  # Evita duplicados exactos por título

    def buscar_por_titulo(self, titulo):
        objetivo = titulo.strip().lower()
        actual = self.raiz
        while actual is not None:
            clave_actual = actual.contenido.titulo.strip().lower()
            if objetivo == clave_actual:
                return actual.contenido
            if objetivo < clave_actual:
                actual = actual.izquierda
            else:
                actual = actual.derecha
        return None

    def obtener_in_orden(self):
        lista = ListaContenidos()
        self._in_orden_rec(self.raiz, lista)
        return lista

    def _in_orden_rec(self, nodo, lista):
        if nodo is None:
            return
        self._in_orden_rec(nodo.izquierda, lista)
        lista.agregar_final(nodo.contenido)
        self._in_orden_rec(nodo.derecha, lista)

    def obtener_top_calificados(self):
        lista = self.obtener_in_orden()
        lista.ordenar_por_calificacion_desc()
        return lista