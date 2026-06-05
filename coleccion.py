def añadir_elemento(coleccion, titulo, autor, genero, tipo, valoracion = None):
    elemento = {
        'titulo': titulo,
        'autor': autor,
        'genero': genero,
        'tipo': tipo,
        'valoracion': valoracion
    }
    coleccion.append(elemento)
def eliminar_elemento(coleccion, titulo):
    for elemento in coleccion:
        if elemento['titulo'].lower() == titulo.lower():
            coleccion.remove(elemento)
            return True
    return False
def buscar_elemento(coleccion, titulo):
    for elemento in coleccion:
        if elemento['titulo'].lower() == titulo.lower():
            return elemento
    return None
def listar_elementos(coleccion):
    return coleccion
def actualizar_elemento(coleccion, titulo, nuevo_titulo=None, nuevo_autor=None, nuevo_genero=None, nuevo_tipo=None, nueva_valoracion=None):
    for elemento in coleccion:
        if elemento['titulo'].lower() == titulo.lower():
            if nuevo_titulo:
                elemento['titulo'] = nuevo_titulo
            if nuevo_autor:
                elemento['autor'] = nuevo_autor
            if nuevo_genero:
                elemento['genero'] = nuevo_genero
            if nuevo_tipo:
                elemento['tipo'] = nuevo_tipo
            if nueva_valoracion is not None:
                elemento['valoracion'] = nueva_valoracion
            return True
    return False

