def menu():
    print("\nMenú Principal\n")
    print("1. Agregar consola")
    print("2. Buscar consola por sigla")
    print("3. eliminar consola")
    print("4. Mostrar todas las consolas")
    print("5. Salir\n")

def op_seleccion():
    while True:
        try:
            op = int(input("ingrese una opcion: "))
            return op
        except ValueError:
            print("ingrese una opcion del 1 al 5")

def vali_sigla(sigla):
    if len(sigla) < 2 or len(sigla) > 5 or not sigla.isupper():
        return False
    for consolas in lista_consolas:
        if consolas['sigla'] == sigla:
         return False
    else:
        return True
    
def vali_nombre(nombre):
    if len(nombre) < 3 or len(nombre) > 40 or nombre.strip() == "":
        return False
    else:
        return True
    
def vali_fabricante(fabricante):
    if len(fabricante) < 2 or len(fabricante) > 30 or fabricante.strip() == "":
        return False
    else:
        return True
    
def vali_año(año):
    if año < 1972 or año > 2025:
        return False
    else:
        return True


def vali_precio(precio):
    if precio <= 0:
        return False
    else:
        return True


def vali_stock(stock):
    if stock < 0:
        return False
    else:
        return True



def agregar_consola():

    sigla = input("ingrese las siglas de la consola(entre 2 y 5 caracteres, solo letras mayúsculas, no puede existir previamente): ")
    nombre = input("ingrese el nombre de la consola(entre 3 y 40 caracteres, no puede estar vacío): ")
    fabricante = input("ingrese el nombre del fabricante de la consola( entre 2 y 30 caracteres, no puede estar vacío): ")
    while True:
        try:
         año = int(input("ingrese el año de lanzamiento de la consola(número entero entre 1972 y 2025): "))
         break
        except ValueError:
            print("el año de ser un número entero entre 1972 y 2025")
    while True:
        try:
         precio = float(input("ingrese el precio de la consola(número decimal mayor a 0): "))
         break
        except ValueError:
            print("el año debe ser un número decimal mayor a 0")
    while True:
     try:
       stock = int(input("ingrese el stock de la consola(número entero mayor o igual a 0): "))
       break
     except ValueError:
        print("el numero de stock de debe ser un número entero mayor o igual a 0")

    if vali_año(año) and vali_nombre(nombre) and vali_sigla(sigla) and vali_fabricante(fabricante) and vali_precio(precio) and vali_stock(stock):
        consolas = {"sigla": sigla, "nombre": nombre, "fabricante": fabricante, "año": año}
        lista_consolas.append(consolas)
        ventas = {"sigla": sigla, "precio": precio, "stock": stock}
        lista_ventas.append(ventas)
        print("consola registrada con exito")
    else:
        print("Error, ingresó los datos incorrectamente, vuelva a intentar")

def buscador_consolas(consola_buscar):
     consola_buscar = consola_buscar.upper()
     for indice,consolas in enumerate(lista_consolas):
        if consolas["sigla"] == consola_buscar:
            return indice
     return -1
        
def buscar_consola():
    if len(lista_consolas) == 0:
        print("la lista se encuentra vacia")
        return
    else:
     buscar = input("ingrese las siglas de la consola a buscar: ").upper()
     indice = buscador_consolas(buscar)
     if indice != -1:
         consolas = lista_consolas[indice]
         venta_consola = lista_ventas[indice]
         print("===Consola Encontrada===")
         print(f"Sigla:      {consolas['sigla']}")
         print(f"Nombre:     {consolas['nombre']}")
         print(f"Fabricante: {consolas['fabricante']}")
         print(f"Año:        {consolas['año']}")
         print(f"Precio:     ${venta_consola['precio']}")
         print(f"Stock:      {venta_consola['stock']} unidades")
     else:
         print(f"no se encontro una consola con las siglas '{buscar.upper()}'")

def eliminar_consola():
    if len(lista_consolas) == 0:
        print("la lista se encuentra vacia")
        return
    else:
     eliminar = input("ingrese las siglas de la consola a eliminar: ").upper()
     indice = buscador_consolas(eliminar)
     if indice != -1:
         lista_consolas.pop(indice)
         lista_ventas.pop(indice)
         print(f"la consola '{eliminar.upper()}' a sido eliminada con exito")
     else:
         print(f"no se encontro una consola con las siglas '{eliminar.upper()}'")

def mostrar_consolas():
    if len(lista_consolas) == 0:
        print("la lista se encuentra vacia")
        return
    else:
     if len(lista_consolas) == 0:
        print("El sistema está vacío. No hay consolas registradas.")
        return
     else:
        print("=========================")
        print("LISTADO COMPLETO DE CONSOLAS")
        print("=========================")

        for indice, consolas in enumerate(lista_consolas):
            print(f"Sigla: {consolas['sigla']} | {consolas['nombre']} | {consolas['fabricante']} | {consolas['año']} | ${lista_ventas[indice]['precio']} | Stock: {lista_ventas[indice]['stock']}")
        print("=========================")
        print(f"Total de consolas: {len(lista_consolas)}")
  
lista_consolas = []
lista_ventas = []

while True:
    menu()
    op = op_seleccion()

    if op == 1:
        agregar_consola()
    elif op == 2:
        buscar_consola()
    elif op == 3:
        eliminar_consola()
    elif op == 4:
        mostrar_consolas()
    elif op == 5:
        print("Hasta la proxima!!")
        break
    else:
        print("ingrese una opcion del 1 al 5")
