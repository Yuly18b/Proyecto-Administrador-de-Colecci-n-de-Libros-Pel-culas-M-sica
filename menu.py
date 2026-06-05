from coleccion import añadir_elemento, eliminar_elemento, buscar_elemento, listar_elementos, actualizar_elemento
from persistencias import cargar_coleccion, guardar_coleccion
def menu():
    coleccion = cargar_coleccion()
    while True:
        print("\nMenú de Gestión de Colección")
        print("1. Añadir elemento")
        print("2. Eliminar elemento")
        print("3. Buscar elemento")
        print("4. Listar elementos")
        print("5. Actualizar elemento")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == '1':
            titulo = input("Título: ")
            autor = input("Autor: ")
            genero = input("Género: ")
            tipo = input("Tipo (libro, película, serie): ")
            valoracion = input("Valoración (opcional): ")
            valoracion = float(valoracion) if valoracion else None
            añadir_elemento(coleccion, titulo, autor, genero, tipo, valoracion)
            guardar_coleccion('data.json', coleccion)
            print("Elemento añadido exitosamente.")
        elif opcion == '2':
            titulo = input("Título del elemento a eliminar: ")
            if eliminar_elemento(coleccion, titulo):
                guardar_coleccion('data.json', coleccion)
                print("Elemento eliminado exitosamente.")
            else:
                print("Elemento no encontrado.")
        elif opcion == '3':
            titulo = input("Título del elemento a buscar: ")
            elemento = buscar_elemento(coleccion, titulo)
            if elemento:
                print(f"Elemento encontrado: {elemento}")
            else:
                print("Elemento no encontrado.")
        elif opcion == '4':
            elementos = listar_elementos(coleccion)
            if elementos:
                for idx, elem in enumerate(elementos, 1):
                    print(f"{idx}. {elem}")
            else:
                print("No hay elementos en la colección.")
        elif opcion == '5':
            titulo = input("Título del elemento a actualizar: ")
            nuevo_titulo = input("Nuevo título (dejar en blanco para no cambiar): ")
            nuevo_autor = input("Nuevo autor (dejar en blanco para no cambiar): ")
            nuevo_genero = input("Nuevo género (dejar en blanco para no cambiar): ")
            nuevo_tipo = input("Nuevo tipo (dejar en blanco para no cambiar): ")
            nueva_valoracion = input("Nueva valoración (dejar en blanco para no cambiar): ")
            nueva_valoracion = float(nueva_valoracion) if nueva_valoracion else None
            if actualizar_elemento(coleccion, titulo, nuevo_titulo, nuevo_autor, nuevo_genero, nuevo_tipo, nueva_valoracion):
                guardar_coleccion('data.json', coleccion)
                print("Elemento actualizado exitosamente.") 
            else:
                print("Elemento no encontrado.")
        elif opcion == '6':
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")
