import string
import sys

def contar_palabras(texto):
    texto_procesado= texto.lower()
    for signo in string.punctuation:
        texto_procesado=texto_procesado.replace(signo,"")
    palabras=texto_procesado.split()
    palabras_diferentes={}
    for palabra in palabras:
        if (palabra in palabras_diferentes):
            palabras_diferentes[palabra]+=1
        else:
            palabras_diferentes[palabra]=1
    return palabras_diferentes
#fin de la funcion contar_palabras

def estadisticas_texto(texto):
    diccionario_palabras= contar_palabras(texto)
    #numero total de palabras
    total_palabras=sum(diccionario_palabras.values())

    #logitud media de las palabras
    longitud_total=0
    for clave,valor in diccionario_palabras.items():
        longitud_total+=len(clave)*valor
    longitud_media=longitud_total//total_palabras

    #localizar la palabra mas larga
    larga=list(diccionario_palabras.keys())[0]
    for clave,valor in diccionario_palabras.items():
        if len(clave)>len(larga):
            larga=clave


    #localizar la palabra mas frecuente
    frecuencia= list(diccionario_palabras.values())[0]
    p_frecuente= list(diccionario_palabras.keys())[0]
    for clave,valor in diccionario_palabras.items():
        if valor>frecuencia:
            frecuencia=valor
            p_frecuente=clave

    return (total_palabras, longitud_media, larga,p_frecuente)
#fin de la funcion estadisticas_texto

def leer_documento():
    usuario = input("dime que archivo txt quieres examinar:")
    archivo_lectura=open(usuario,"r")
    docuemento=archivo_lectura.read()
    archivo_lectura.close()
    return docuemento
#fin de la funcion leer documento

documento = leer_documento()
diccionario=contar_palabras(documento)
print ("visulizacion del diccionario en pares clave:valor")
for clave,valor in sorted(diccionario.items()):
    print (f"{clave}:{valor}")

print("\nestadisticas de texto segun el texto leido")
total_palabras, longitud_media, larga, p_frecuente=estadisticas_texto(documento)
print (f"el total de las palabras es: {total_palabras} palabras")
print (f"la longitud media de todas las palabras es: {longitud_media} letras")
print (f"la palabra mas larga es: \"{larga}\"")
print(f"la palabra que aparece con mayor frecuencia es: \"{p_frecuente}\"")




