import random

def division():
    try:
        numA= float(input("dime el primer numero: "))
        numB= float(input("dime el segundo numero: ")) 
        
        if numB==0:
            print("no es posible dividir por 0")
            return
        cociente=int(numA//numB)
        resto= numA%numB
        divisionReal= numA/numB
        print (f"el cociente es: {cociente}")
        print (f"el resto es: {resto}")
        print(f"la division con decimales es: {divisionReal:.4f} ")
    except ValueError:
        print ("tienes que introducir un número")
#fin de la funcion division

def potencia():
    try:
        base= float(input("dime la base: "))
        exponente= int(input("dime el exponente: "))
        resultado = base**exponente
        print (f"el resultado de tu pontecia es {resultado:.2f}")
    except ValueError:
        print ("tienes que introducir un numero")
#fin de la funcion potencia

def rango():
    try:
        numA= int(input("dime el primer numero: "))
        numB= int(input("dime el segundo numero: "))
        suma=0
        if(numA>numB):
            print (f"de los dos numeros el menor es el {numB} y el mayor es el {numA}")
            numAux= numB
            numB=numA
            numA=numAux
        else:
            print (f"de los dos numeros el menor es el {numB} y el mayor es el {numA}")
        for numero in range(numA,numB+1):
            suma= suma+numero
        print(f"el total de la suma del rango entre {numA} y {numB} es: {suma}")
    except ValueError:
        print("debes introducir un número")
#fin de la funcion rango

def listas():
    total=0
    try:
        longitud= int(input("dime el tamaño de la lista"))
        if(longitud<=0):
            return
        lista1=[]
        for i in range(longitud):
            numero=(random.randint(1,100))
            lista1.append(numero)
        lista2=[]
        for i in range(longitud):
            numero=(random.randint(101,200))
            lista2.append(numero)
        for numero in lista1:
            total += numero
        for numero in lista2:
            total += numero
        print(f"Lista 1: {lista1}")
        print ("la lista dos tiene los siguientes numeros: ")
        for i in lista2:
            print (f"{i} ", end="")
        print (f"\nel total de las dos listas es {total}")
    except ValueError:
        print ("debes introducir un numero")
    #fin de la funcion listas
#fin de la funcion listas

def menu():
    while True:
        print ("MENÚ DE CALCULOS")
        print ("[1] division")
        print ("[2] potencia")
        print ("[3] rango")
        print ("[4] lista")
        print ("[5] SALIR")
        opcion = int(input("escoge entre las opciones anteriores:"))

        if(opcion==1):
            division()
        if(opcion==2):
            potencia()
        if(opcion==3):
            rango()
        if (opcion==4):
            listas()
        if (opcion==5):
            print ("saliendo del programa...")
            break
        else:
            print ("error en opcion, revisalo")
#fin de la funcion menu

menu()