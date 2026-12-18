
# Main.py, código principal para la ejecución del sistema de streaming.
# Desde aqui se llaman los demas codigos y se ejecuta el menu principal

# Rafael Enrique Constanzo

from plataforma_streaming import PlataformaStreaming


def cargar_catalogo_inicial(plataforma):
    plataforma.registrar_contenido("C01", "Interestelar", "Ciencia Ficción", 169, 4.9)
    plataforma.registrar_contenido("C02", "El Padrino", "Drama", 175, 4.8)
    plataforma.registrar_contenido("C03", "Planeta Tierra II", "Documental", 58, 4.9)
    plataforma.registrar_contenido("C04", "Parasitos", "Suspenso", 132, 4.7)
    plataforma.registrar_contenido("C05", "Dark", "Misterio", 60, 4.6)
    plataforma.registrar_contenido("C06", "Coco", "Animación", 105, 4.8)


def leer_entero(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit():
            return int(valor)
        print("Entrada inválida. Escribe un número entero.")


def leer_flotante(mensaje):
    while True:
        valor = input(mensaje).strip().replace(",", ".")
        try:
            return float(valor)
        except ValueError:
            print("Entrada inválida. Escribe un número (ej. 4.5).")


def ejecutar_menu():
    plataforma = PlataformaStreaming("StreamCore")
    cargar_catalogo_inicial(plataforma)

    while True:
        print("\n================ PLATAFORMA STREAMING ================")
        print("1. Insertar contenido en catálogo (BST)")
        print("2. Buscar contenido por título (BST Search)")
        print("3. Ver catálogo ordenado alfabéticamente (In-Orden)")
        print("4. Ver Top Mejor Calificados (Insertion Sort)")
        print("5. Encolar título en Up-Next (Cola FIFO)")
        print("6. Reproducir siguiente (Desencolar -> Apilar Historial)")
        print("7. Ver cola Up-Next")
        print("8. Ver historial y volver al video anterior (Pila LIFO)")
        print("0. Salir")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            id_c = input("ID: ").strip()
            titulo = input("Título: ").strip()
            genero = input("Género: ").strip()
            duracion = leer_entero("Duración (min): ")
            calificacion = leer_flotante("Calificación (0.0 - 5.0): ")
            if plataforma.registrar_contenido(id_c, titulo, genero, duracion, calificacion):
                print("Contenido insertado en el catálogo.")
            else:
                print("Ya existe un contenido con ese título.")

        elif opcion == "2":
            titulo = input("Título a buscar: ").strip()
            resultado = plataforma.buscar_contenido(titulo)
            if resultado:
                print(f"Encontrado: {resultado}")
            else:
                print("No se encontró el título en el catálogo.")

        elif opcion == "3":
            plataforma.mostrar_catalogo_alfabetico()

        elif opcion == "4":
            plataforma.mostrar_top_calificados()

        elif opcion == "5":
            titulo = input("Título a encolar: ").strip()
            encolado = plataforma.encolar_por_titulo(titulo)
            if encolado:
                print(f"Agregado a Up-Next: {encolado}")
            else:
                print("Título no encontrado en el catálogo.")

        elif opcion == "6":
            reproduciendo = plataforma.reproducir_siguiente()
            if reproduciendo:
                print(f"Reproduciendo ahora (y guardado en historial): {reproduciendo}")
            else:
                print("La cola Up-Next está vacía.")

        elif opcion == "7":
            plataforma.mostrar_cola()

        elif opcion == "8":
            plataforma.mostrar_historial()
            retroceder = input("¿Desapilar actual para volver al anterior? (s/n): ").strip().lower()
            if retroceder == "s":
                anterior = plataforma.volver_anterior()
                if anterior:
                    print(f"Volviste a: {anterior}")
                else:
                    print("No hay un video anterior en el historial.")

        elif opcion == "0":
            print("Cerrando sistema...")
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    ejecutar_menu()