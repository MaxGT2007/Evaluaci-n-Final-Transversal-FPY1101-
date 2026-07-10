#esta es una funcion que solo nos sive para mostrar el menu al usuario
def mostrar_menu():
   print("========== MENÚ PRINCIPAL ==========")
   print("1. Unidades por categoría")
   print("2. Búsqueda de productos por rango de precio")
   print("3. Actualizar precio de producto")
   print("4. Agregar producto")
   print("5. Eliminar producto")
   print("6. Salir")
   print("=====================================")

#esta sirve para pedir una opcion
def pedir_opcion():
  opcion = 0
  seguir = True
  while seguir:
     try:
            ingreso = int(input("ingrese opcion:"))
            if 1 <= ingreso <= 6:
                opcion = ingreso
                seguir = False
            else:
             print("ERROR: opcion ingresada invalida, intente del 1 al 6")
     except ValueError:
        print("deve ingresar valores enteros")
  return opcion

#esta nos sirve para la funcion de la opcion 1 
def unidades_por_categoria(dicc_info, dicc_stock_precio):
   categoria_buscar = input("ingrese categoria a consultar: ").strip().upper()
   total_unidades = 0
   for codigo in dicc_info:
        if dicc_info[codigo]["categoria"].upper() == categoria_buscar:
            total_unidades = total_unidades + dicc_stock_precio[codigo]["stock"]     
   print(f"El total de unidades disponibles es: {total_unidades}")
    
#esta nos sirve para la fucion de la opcion 2 
def Buscar_por_precio(dicc_info, dicc_stock_precio):
    seguir = True
    p_min = 0
    p_max = 0

    while seguir:
        try:
            p_min = int(input("ingrese precio minimo: "))
            p_max = int(input("ingrese precio maximo: "))
            seguir = True
        except ValueError:
           print("Debe ingresar valores enteros")
    resultados = []       
    for codigo in dicc_stock_precio:
       precio_prod = dicc_stock_precio[codigo]["precio"]
       if p_min <= precio_prod <= p_max:
          nombre_prod = dicc_info[codigo]["nombre"]
          resultados.append(f"{nombre_prod}--{codigo}")
    print(f"Los productos encontrados son: {resultados}")

# esta nos sirve para la funcion de  la opcion 3
def Actualizar_precio_de_producto(dicc_stock_precio):
    seguir = True
    while seguir:
       codigo = input("ingrese codigo del producto: ").strip().upper()

       if codigo in dicc_stock_precio:
           try: 
               nuevo_precio = int(input("ingrese nuevo precio: "))
               if nuevo_precio > 0:
                     dicc_stock_precio[codigo]["precio"] = nuevo_precio
                     print(f"Precio del producto {codigo} actualizado correctamente")
               else:
                print("el precio del producto de ser mayor a zero ")
           except ValueError:
            print("deve ingresar un valor que sea entero para el precio")
       else:
        print("el codigo no existe")


#la opcion 4 no alcanze a terminarlo , por varios errores mios que no vi, asi que opte por borrarlo, la mentablemente no lo pude agregar al final  


# esta nos sirve para la funcion que es para eliminar , opcion 5
def Eliminar_producto(dicc_info, dicc_stock_precio):
    codigo = input(int("ingrese codigo del producto que desea eliminar: ")).strip.upper()

    if codigo in dicc_info:
       dicc_info.pop(codigo)
       dicc_stock_precio.pop(codigo)
       print(f"El producto con codigo {codigo} fue eliminado exitosamente")
    else:
       print("el codigo no existe ")
       



#Desde aqui empieza el programa principal
productos_info ={ 
   "M003":{"nombre": "Snack Dental", "categoria":"HIGIENE","marca": "Funpet", "peso": 0.5, "importado": False,"cachorro": True},
   "M004":{"nombre": "Shomapoo suave","categoria":"HIGIENE","marca": "PetClean", "peso":0.1,"impotado": True,"cachorro": False},
   "M005":{"nombre": "Correa Nylo","categoria":"ACCESORIO", "marca": "Doggy", "peso":0.2,"importado": False, "cachorro":False}
}
producto_valores = {
   "M003":{"stock":5, "precio":6500},
   "M004":{"stock":1, "precio":8990},
   "M005":{"stock":20,"precio":12000}
}

#programa de ciclo con opciones de el menu donde el usuario tiene que eligir
opcion = 0

while opcion != 6:
   mostrar_menu()
   opcion = pedir_opcion()

   match opcion:
      case 1:
         unidades_por_categoria(productos_info, producto_valores)
      case 2:
         Buscar_por_precio(productos_info, producto_valores)
      case 3:
         Actualizar_precio_de_producto(producto_valores)
      case 5:
         Eliminar_producto(productos_info, producto_valores)
      case 6:
         print("Programa finalizado")

