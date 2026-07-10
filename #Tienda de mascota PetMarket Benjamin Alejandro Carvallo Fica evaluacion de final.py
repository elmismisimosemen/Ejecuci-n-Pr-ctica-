#Tienda de mascota PetMarket 

productos = {

    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
}

stock = {

    'M001':[32990, 12],
    'M002':[9990, 0],
    'M003':[5490, 25],
    'M004':[7990, 5],
    'M005':[11990, 7],
    'M006':[24990, 3],
    
}
#Definicion de variable bkn

def validar_no_vacio(texto):
    return texto.strip() != ""

def validar_peso(peso_kg):
    return peso_kg > 0

def validar_sn(respuesta):
    return respuesta.lower() in ['s', 'n']

def validar_precio(precio):
    return precio > 0

def validar_unidades(unidades):
    return unidades >= 0

def unidades_categoria(categoria):
    total_unidades = 0
    cat_buscada = categoria.lower()
    
    for cod, datos in productos.items():
        if datos[1].lower() == cat_buscada:
            if cod in stock:
                total_unidades += stock[cod][1]
                
    print(f"El total de unidades disponibles es: {total_unidades}")

def busqueda_precio(p_min, p_max):
    resultados = []
    for cod, datos_stock in stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        if p_min <= precio <= p_max and unidades > 0:
            nombre_prod = productos[cod][0]
            resultados.append(f"{nombre_prod}--{cod}")
            
    if len(resultados) == 0:
        print("No hay productos en ese rango de precios.")
    else:
        resultados.sort() 
        print(f"Los productos encontrados son: {resultados}")

def actualizar_precio(codigo, nuevo_precio):
    cod_upper = codigo.upper()
    if cod_upper in stock:
        stock[cod_upper][0] = nuevo_precio
        return True
    return False

def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, units):
    cod_upper = codigo.upper()
    if cod_upper in productos:
        return False
        
    bool_importado = True if es_importado.lower() == 's' else False
    bool_cachorro = True if es_para_cachorro.lower() == 's' else False
    
    productos[cod_upper] = [nombre, categoria, marca, peso_kg, bool_importado, bool_cachorro]
    stock[cod_upper] = [precio, units]
    return True

def eliminar_producto(codigo):
    cod_upper = codigo.upper()
    if cod_upper in productos:
        productos.pop(cod_upper)
        stock.pop(cod_upper)
        return True
    return False

#Menu 100% Real no fake

def menu_principal():
    print("\n****Menu principal****")
    print("1. Unidades por categoria")
    print("2. Busqueda de productos por rango de precio")
    print("3. Atualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")

def leer_opcion():
    try:
        opcion = int(input("Ingrese opción: "))
        return opcion
    except ValueError:
        return 0
while True:
    menu_principal()
    opcion = leer_opcion()
    
    if opcion == 6:
        print("Programa finalizado.")
        break
        
    elif opcion == 1:
        categoria = input("Ingrese categoría a consultar: ")
        unidades_categoria(categoria)
        
    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                else:
                    print("Debe ingresar valores válidos (mínimo menor o igual a máximo).")
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(p_min, p_max)
        
    elif opcion == 3:
        while True:
            codigo = input("Ingrese código del producto: ")
            while True:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if validar_precio(nuevo_precio):
                        break
                    print("Error: El precio debe ser un número entero mayor que cero.")
                except ValueError:
                    print("Error: Debe ingresar un número entero.")
            
            if actualizar_precio(codigo, nuevo_precio):
                print("Precio actualizado")
            else:
                print("El código no existe")
                
            resp = input("¿Desea actualizar otro precio (s/n)?: ")
            if resp.lower() == 'n':
                break
                
    elif opcion == 4:
        codigo = input("Ingrese código del producto: ")
        if not validar_no_vacio(codigo):
            print("Error: El código no puede estar vacío.")
            
            
        nombre = input("Ingrese nombre: ")
        if not validar_no_vacio(nombre):
            print("Error: El nombre no puede estar vacío.")
            
            
        categoria = input("Ingrese categoría: ")
        if not validar_no_vacio(categoria):
            print("Error: La categoría no puede estar vacía.")
            
            
        marca = input("Ingrese marca: ")
        if not validar_no_vacio(marca):
            print("Error: La marca no puede estar vacía.")
            
            
        try:
            peso_kg = float(input("Ingrese peso (kg): "))
            if not validar_peso(peso_kg):
                print("Error: El peso debe ser mayor a cero.")
                
        except ValueError:
            print("Error: Debe ingresar un decimal válido.")
            
            
        es_importado = input("¿Es importado? (s/n): ")
        if not validar_sn(es_importado):
            print("Error: Ingrese 's' o 'n'.")
           
            
        es_para_cachorro = input("¿Es para cachorro? (s/n): ")
        if not validar_sn(es_para_cachorro):
            print("Error: Ingrese 's' o 'n'.")
            
            
        try:
            precio = int(input("Ingrese precio: "))
            if not validar_precio(precio):
                print("Error: El precio debe ser mayor a cero.")
                
        except ValueError:
            print("Error: Debe ingresar un entero válido.")
        
            
        try:
            units = int(input("Ingrese unidades: "))
            if not validar_unidades(units):
                print("Error: Unidades no pueden ser negativas.")
               
        except ValueError:
            print("Error: Debe ingresar un entero válido.")
            
            
        if agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, units):
            print("Producto agregado")
        else:
            print("El código ya existe")
            
    elif opcion == 5:
        codigo = input("Ingrese código del producto a eliminar: ")
        if eliminar_producto(codigo):
            print("Producto eliminado")
        else:
            print("El código no existe")
            
    else:
        print("Debe seleccionar una opción válida(1-6)")