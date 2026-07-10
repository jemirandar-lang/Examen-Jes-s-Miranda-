# Examen Final Jesus Miranda  Seccion 011D Profesor: Ronald Villalobos
planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004' : [35990, 6],
    'F005' : [159990, 2],
    'F006': [18990, 15]
}
def leer_opcion():
    try:
        opcion= int(input("Ingrese una opcion del (1-6): "))
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Opcion invalida")
            return None
    except ValueError:
        print("Opcion invalida. Ingrese una opcion veridica")
        return None

def buscar__codigoo(codigoo):
    if codigoo in inscripciones:
        return True
    return False

def val_codigo(codigoo):
    if codigoo.strip() == "" or buscar__codigoo(codigoo):
        return False
    return True

def val_nombre(nombre):
    if nombre.strip() == "":
        return False
    return True
def val_tipo(tipo):
    if tipo in  ['mensual','trimestral', 'anual']:
        return True
    return False

def val_duracion(duracion):
    if duracion>0:
        return True
    return False

def val_horario(horario):
    if horario.strip() =="":
        return True
    return False

def val_precio(precio):
    if precio>0:
        return True
    return False

def val_cupos(cupos):
    if val_cupos >=0:
        return True
    return False

def cupos_tipos(tipos_buscar):
    total_cupos = 0
    tipos_buscar = tipos_buscar.lower
    for codigoo,datos_plan in planes.items():
        tipo_plan= datos_plan[1]
        if tipo_plan== tipos_buscar:
            datos_inscripciones = inscripciones[codigoo]
            cupos = datos_inscripciones[1]
            total_cupos = total_cupos + cupos
    print(f"total de cupos dispo para tipo de planes {tipos_buscar} : {total_cupos}")

def busqueda_precio(p_min,p_max):
    resul=[]
    for codigoo, datos_inscripciones in inscripciones.items():
        precio= val_precio[0]
        cupos= datos_inscripciones[1]
        if p_min <= precio <=p_max and cupos > 0:
            datos_plan= planes[codigoo]
            nombre_plan= datos_plan[0]
            formato = f"{nombre_plan}---{codigoo}"
            resul.append(formato)
    if len(resul) ==0:
        print("No hay planes en ese rango de precios:( ")
    else:
        resul.sort()
        print("\nPlanes encontrados (ordenados alfabeticamente)")
        for plan in resul:
            print(plan)

def actualiza_precio(codigoo,nuevo_precio):
    if buscar__codigoo(codigoo):
        inscripciones[codigoo][0] = nuevo_precio
        return True
    return False

def agregar_plan(codigoo, nombre , tipo , duracion ,acceso_piscina , incluye_clases , horario , precio , cupos):
    planes[codigoo] = [codigoo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos]
    inscripciones[codigoo] = [precio,cupos]
    print("Su plan se registro con exito :D !!!!!")

while True:
    print("---------MENU PRINCIPAL---------")
    print("\n1-Cupos por tipo de plan")
    print("\n2-Busqueda de planes por rango de precios")
    print("\n3-Actualizar precio de plan")
    print("\n4-Agregar plan")
    print("\n5-Eliminar plan")
    print("\n6-Salir del programa")
    print("--------------------------------")
    opcion= leer_opcion()
    
    if opcion ==1:
        tipo= input("Ingrese el tipo de plan (Mensual-Trimestral-Anual)")
        cupos_tipos(tipo)
    elif opcion==2:
        try:
            p_min= int(input("Ingrese el valor minimo:"))
            p_max= int(input("Ingrese el valor maximo: "))
            if p_min>=0 and p_max>=0 and p_min<=p_max:
                busqueda_precio(p_min,p_max)
            else:
                print("Error los valores deben ser mayor a 0 y el minimo debede ser menor o igual al precio maximo.")
        except ValueError:
            print("Debe ingresar valores positivos")
    elif opcion == 3:
        while True:
            codigoo= input("Ingrese el codigo del plan a modificar: ").upper
            try:
                nuevo_precio= int(input("Ingrese el nuevo precio: "))
                if nuevo_precio>0:
                    resul= actualiza_precio(codigoo,nuevo_precio)
                    if resul == True:
                        print("Precio actualizado")
                    else:
                        print("el codigo no existe")
                else:
                    print("El valor debe ser entero positivo")
            except ValueError:
                print("El valor debe ser un numero entero")
            respu=input("Desea actualizar el precio s/n?: ").lower
            if respu == "n":
                break
    elif opcion ==4:
        print("Formulario para agregar nuevo plan")
        codigoo= input("Codigo: ").upper()
        if not val_codigo(codigoo):
            print("codigo vacio")
            continue
        nombre = input("Nombre del plan: ")
        if not val_nombre(nombre):
            print(" El nombre no puede estar vacío")
            continue

        tipo = input("Tipo (mensual, trimestral, anual): ").lower()
        if not val_tipo(tipo):
            print("Tipo invalido")
            continue
        try:
            duracion= int(input("duracion en mese: "))
            if not val_duracion(duracion):
                print("La duracion debe ser mayor a 0")
                continue
        except ValueError:
            print("Error debe ingresar un valor entero")
            continue
        piscina = input("Incluye piscina s/n?: ").lower
        if piscina == "s":
            acceso_piscina = True
        elif piscina == "n":
            acceso_piscina = False
        else:
            print("Debe ingresar 's' o 'n' ")
            continue
        
        clases= input("Incluye clases grupales s/n?: ").lower()
        if clases =="s":
            acceso_clases= True
        elif clases == "n":
            acceso_clases = False
        else:
            print("Debe ingresar 's' o 'n' ")
            continue
        horario= input("Horario( libre,mañana,tarde,noche) ")
        if not val_horario(horario):
            print("El horario no puede estar vacio")
            continue
        try:
            precio=int(input("Precio mensual: "))
            if not val_precio (precio):
                print("El precio debe de ser mayor a 0")
                continue
        except ValueError:
            print("Debe ingresar un valor positivo")
            continue

        try:
            cupos = int(input("Cantidad de cupos: "))
            if not val_cupos(cupos):
                print("Los cupos deben ser mayor o igual a 0")
                continue
        except ValueError:
            print("Debe ingresar un numero positivo")
            continue
        agregar_plan(codigoo,nombre ,tipo,duracion,piscina,clases,horario,precio,cupos)
    elif opcion == 6:
        print("Gracias por usar este programa!!!")
        break
    