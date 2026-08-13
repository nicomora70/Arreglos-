import back
import front


miembros = back.obtener_miembros()
front.mostrar_miembros(miembros)

registro = back.obtener_registro()
front.mostrar_registro(registro)


segundo = back.obtener_segundo_miembro()
front.mostrar_segundo_miembro(segundo)


dato = back.obtener_dato_registro(1, 1)
front.mostrar_dato_registro(dato)


miembros = back.insertar_miembro(2, "Estructura de Datos")
front.mostrar_miembros(miembros)


back.eliminar_dato_registro(2, 2)

# Buscar en la lista de miembros
buscar = "Estructura de Datos"
encontrado, indice = back.buscar_miembro(buscar)
front.mostrar_resultado_busqueda(encontrado, buscar, indice)

# Buscar en el registro (fila 2)
buscar = "Nordico"
encontrado, indice = back.buscar_en_registro(2, buscar)
front.mostrar_resultado_busqueda(encontrado, buscar, indice)