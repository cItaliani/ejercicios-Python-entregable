def pide_numero_entero():
    while True:
        try:
            numero=int(input("dime un numero positivo entero: "))
            if numero>=0:
                return numero
            else:
                print("el número no es válido, por favor revisalo")
        except ValueError:
            print ("debes introducir un numero ENTERO y POSITIVO")
#fin de la funcion pide_numero_entero

def comprueba_isbn(isbn):
    isbn_limpio=isbn.replace("-","").replace(" ","")
    if len(isbn)!=10:
        return False
    if not(isbn_limpio[-1].isdigit() or isbn_limpio[-1].upper()=="X"):
        return False
    if not isbn_limpio[:9].isdigit():
        return False
    else:
        return True
#fin de la funcion comprueba_isbn

def pide_libro():
    titulo= input ("dime el titulo del libro: ")
    autor= input("dime el autor: ")
    while True:
        isbn= input("dime el ISBN: ")
        resultado= comprueba_isbn(isbn)
        if resultado==True:
            break
        else:
            print("el ISBN introducido no es correcto")
    print ("ahora te vamos a pedir el numero de paginas(tiene que ser un nnumero entero positivo):")
    n_paginas_comprobado= int(pide_numero_entero())
    return titulo,autor,isbn,n_paginas_comprobado
#fin de la funcion pide_libro

def guardar(milista):
    archivo_datos=open("archivo.txt","w")
    for titulo,autor,isbn,npaginas in milista:
        archivo_datos.write(f"{titulo};{autor};{isbn};{npaginas}\n")
    archivo_datos.close()
#fin de la funcion guardar

def leer(archivo="archivo.txt"):
    lista=[]
    try:
        with open(archivo,"r") as file:
            for linea in file:
                partes=linea.strip().split(";")
                if len(partes)==4:
                    tit, aut, isbn, n_paginas=partes
                    lista.append((tit,aut,isbn,n_paginas))
    except FileNotFoundError:
        print ("no existe el archivo")
        lista=[]
    return lista
#fin de la funcion leer


milista=leer("archivo.txt")
while True:
        print("menu de opciones:")
        print("[1] añadir libro")
        print("[2] mostar lista")
        print("[3] Eliminar elemento de la lista")
        print("[0] salir del programa")
        usuario= input("escoge una pocion de las dadas anteriormente: ")
        
        if usuario=="1":
            # titulo,autor,isbn,n_paginas_comprobado=pide_libro()
            # milista.append((titulo,autor,isbn,n_paginas_comprobado))
            libro=pide_libro()
            milista.append(libro)
        
        elif usuario=="2":
            if len(milista)>=1:
                print(f"{"TITULOS:":<30}{"AUTORES:":<30}{"ISBN´s":<30}{"CANT PÁGINAS:":<30}")
                for tit,aut,isbn,n_paginas in milista:
                    print(f"{tit:<30}{aut:<30}{isbn:<30}{n_paginas:<30}")
            else:
                print("no hay datos que mostrar")

        elif usuario=="3":
            nuevalista=[]
            borra_usuario= input("¿Cual es el título que queires borrar?")
            for tit,aut,isbn,n_paginas in milista:
                if tit!=borra_usuario:
                    nuevalista.append((tit,aut,isbn,n_paginas))
            if len(milista)!=len(nuevalista):
                milista=nuevalista
                print("lista actualizada exitosamente")
        elif usuario=="0":
            print("guardando datos antes de cerrar")
            guardar(milista)
            print("datos guardados con exito, cerrando programa...")
            break
        else:
            print("debes escoger una opcion válida")
