#diccionarios ====================================================================================================

juegos = {
    'G001': ['Eclipse Runner', 'pc 'accion', 'T', True, 'NovaStudio']
    'G002': ['Puzzle Atlas', 'switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'ps, 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'pc 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}

#funciones ===========================================================================================================

def mostrar_menu(): 
    print("======= MENU PRINCIPAL =======")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir ")

def leer_opcion() : 
    try : 
        opcion = int(input("Ingrese su opción: "))

        if opcion > 0  and  opcion <= 6 : 
            return opcion
        else : 
            print("Debe seleccionar una opción válida.")

    except ValueError :
        print("Error. La opción debe ser un número entero. ")

def stock_plataforma(plataforma, juegos, inventario) : 
    total_unidades = 0
    plataforma = nombre.lower()

    for codigo, datos in juegos.items() :
        if datos[1].lower == plataforma : 
            if codigo in inventario : 
                total_unidades += inventario[codigo][1]

    print(f"El total de juegos de {plataforma} es de {total_unidades}")
    
def busqueda_precio(p_min, p_max, juegos, inventario) :
    resultados = []
    for codigo, datos_inventario in inventario.items() :
        precio = datos_inventario[0]
        unidades = datos_inventario[1]

        if p_min <= precio <= p_max and unidades > 0 :
            if codigo in juegos :
                nombre = juegos[codigo][0]
                resultados.append(f"{nombre}--{codigo}")

    resultados.sort() 

    if len(resultados) > 0 :
        print(f"Los juegos encontrados son {resultados}")
    
    else : 
        print("No hay juegos en ese rango de precios. ")

def buscar_codigo(codigo_ingresado, inventario) :
    codigo_buscado = codigo_ingresado.upper()

    if codigo_buscado in inventario: 
        return True
    else : 
        return False
    
def actualizar_precio(codigo_ingresado, nuevo_precio, inventario) :
    if buscar_codigo(codigo_ingresado, inventario) :
        codigo_buscado = codigo_ingresado.upper
        inventario[codigo_buscado][0] = nuevo_precio
        return True 
    
    else:
        return False
    
def validar_texto(texto) :
    if texto.strip() != "" : 
        return True 
    return False 

def validar_clasificacion(clasificacion) :
    if clasificacion.upper() in ["E", "T", "M"] :
        return True
    return False

def validar_multiplayer(multiplayer) :
    if multiplayer.lower() in ["s", "n"] :
        return True
    return False 

def validar_precio(precio) :
    if precio > 0 : 
        return True
    return False

def validar_stock(stock) :
    if stock >= 0 :
        return True
    return False 

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock, juegos, inventario):
    if buscar_codigo(codigo_ingresado, inventario):
        return False
    
    codigo_nuevo = codigo.upper()

    if multiplayer.lower == "s" :
        multiplayer = True
    else : 
        multiplayer = False

    juegos[codigo_nuevo] = [titulo, plataforma, genero, clasificacion.upper(), multiplayer, editor]
    inventario[codigo_nuevo] = [precio, stock]

    return True 

def eliminar_juego(codigo_ingresado, juegos, inventario) : 
    if buscar_codigo(codigo_ingresado, inventario) :
        codigo_eliminar = codigo_ingresado.upper

        del juegos[codigo_eliminar]
        del inventario[codigo_eliminar]

        return True
    else:
        return False
    

while True : 

    mostrar_menu()

    opcion_seleccionada  = leer_opcion()

    if opcion_seleccionada == 1 : 
        nombre = input("Ingrese el nombre de la plataforma (PC, Switch, PS5 o Xbox) : ")
        stock_plataforma(nombre, juegos, inventario)

    elif opcion_seleccionada == 2 : 
        while True:
            try: 
                p_min = int(input("Ingrese el precio mínimo del rango: "))
                p_max = int(input("Ingrese el precio máximo del rango: "))
                
                if p_min >= 0 and p_min <= p_max :
                    busqueda_precio(p_min, p_max, juegos, inventario)
                    break
                else : 
                    print("El precio mínimo debe ser mayor o igual a 0 y menor o igual al máximo.")

            except ValueError :
                print("Debe ingresar valores enteros. ")

    elif opcion_seleccionada == 3 :
        repetir = "s"
        while repetir.lower() == "s" :
            codigo_ingresado = input("Ingrese el código del juego: ")
            nuevo_precio = int(input("Ingrese el nuevo precio del juego: "))

            exito = actualizar_precio(codigo_ingresado, nuevo_precio, inventario)

            if exito : 
                print("Precio actualizado.")
            
            else: 
                print("El código no existe.")

            repetir = input("¿Desea actualizar otro precio? (s / n) : ")
      
    elif opcion_seleccionada == 4 :
        cod = input("Ingrese el código del juego: ")
        tit = input("Ingrese el título del juego: ")
        plat = input("Ingrese la plataforma del juego: ")
        gen = input("Ingrese el género del juego: ")
        clas = input("Ingrese la clasificación del juego (E, T o M) : ")
        multi = input("¿El juego es multiplayer? (s / n) : ")
        edi = input("Ingrese el editor: ")
        
        try:
            precio = int(input("Ingrese el precio del juego: "))
            stock = int(input("Ingrese el stock: "))
        except ValueError :
            print("Debe ingresar números enteros.")
            continue

        if not validar_texto(cod) :
            print("Error. El código no puede estar vacío.")
        if not validar_texto(tit) :
            print("Error. El título no puede estar vacío.")
        if not validar_texto(plat):
            print("Error. La plataforma no puede estar vacía.")
        if not validar_texto(gen):
            print("Error. El género no puede estar vacío.")
        if not validar_clasificacion(clas):
            print("Error. La clasificacion debe ser E, T o M. ")
        if not validar_multiplayer(multi):
            print("Error. Debe ingresar 's' o 'n' para la opción multiplayer")
        if not validar_texto(edi):
            print("Error. El editor no puede estar vacío.")
        if not validar_precio(precio):
            print("Error. El precio debe ser mayor a 0.")
        if not validar_stock(stock):
            print("Error. El stock debe ser mayor o igual a 0.")
        
        else:
            exito = agregar_juego(cod,tit,plat,gen,clas,multi,edi,precio,stock,juegos,inventario)

            if exito :
                print("Juego agregado.")
            
            else:
                print("El código que intenta agregar ya existe.")


    elif opcion_seleccionada == 5 : 
        codigo_eliminar = input("Ingrese el código del juego: ")

        exito = eliminar_juego(codigo_eliminar, juegos, inventario)

        if exito : 
            print("Juego eliminado.")
        else:
            print("El código no existe.")
    elif opcion_seleccionada == 6 : 
        print("Programa finalizado.")
        
        break 