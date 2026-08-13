miembros_1d = ["Nicolas", "Camilo", "Josue", "Juan", "Jenifer"]
registro_2d = [
    ["Nicolas", "Viking", "60000"],
    ["Camilo", "Alianza", "65000"],
    ["Josue", "Nordico", "70000"]
]


def obtener_miembros():
    return miembros_1d


def obtener_registro():
    return registro_2d


def obtener_segundo_miembro():
    return miembros_1d[1]


def obtener_dato_registro(fila, columna):
    return registro_2d[fila][columna]


def insertar_miembro(posicion, nombre):
    miembros_1d.insert(posicion, nombre)
    return miembros_1d


def eliminar_dato_registro(fila, columna):
    del registro_2d[fila][columna]
    return registro_2d


def buscar_miembro(nombre):
    if nombre in miembros_1d:
        indice = miembros_1d.index(nombre)
        return True, indice
    return False, None


def buscar_en_registro(fila, valor):
    if valor in registro_2d[fila]:
        indice = registro_2d[fila].index(valor)
        return True, indice
    return False, None