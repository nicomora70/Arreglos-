def mostrar_miembros(lista):
    print("Lista de Miembros")
    print(lista)


def mostrar_registro(registro):
    print("Registro de Miembros")
    print(registro)


def mostrar_segundo_miembro(miembro):
    print("\nSegundo Miembro")
    print(miembro)


def mostrar_dato_registro(dato):
    print("\nRegistro")
    print(dato)


def mostrar_resultado_busqueda(encontrado, valor, indice):
    if encontrado:
        print("Miembro Encontrado")
        print("Valor:", valor)
        print("Indice:", indice)
    else:
        print("Elemento no encontrado")