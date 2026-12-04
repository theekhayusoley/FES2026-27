###
# EXERCICIS - CSV
# Utilitza csv, UTF-8, newline="" i una carpeta temporal per a les proves.
###

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

# Exercici 1 - Bàsic - Taula de tensions
# Implementa desar_tensions(ruta, tensions) amb csv.writer.
# Escriu la capçalera ["sensor", "volts"] i les files rebudes.
# Amb les dades següents, csv.reader ha de recuperar
# [["sensor", "volts"], ["V1", "3.3"], ["V2", "5.0"]].
# Una llista buida ha de produir només la capçalera.
tensions = [("V1", 3.3), ("V2", 5.0)]

def desar_tensions(ruta,tensions):
    with open(ruta,"r", encoding="utf-8") as fitxer:
        escriptor = csv.writer(fitxer) #prepara una herramienta que pueda escribir en las filas del csv llamada escriptor
        escriptor.writerow(["sensor", "volts"]) #writerow: significa escribir una sola fila, Escribimos la primera fila, que será la cabecera de nuestra tabla.
                                                #Es decir: sensor	volts

        escriptor.writerows(tensions) #writerows: escribir varias filas, Ahora escribimos todas las parejas que tenemos en la lista tensions.
                                      #python coge: ("V1", 3.3), ("V2", 5.0) y las convierte en filas del archivo




# Exercici 2 - Bàsic - Selecció per llindar
# Implementa sensors_en_alerta(ruta, llindar) amb csv.DictReader.
# El CSV d'entrada té la capçalera sensor,valor,unitat i valors finits vàlids.
# Retorna els noms amb valor >= llindar, conservant l'ordre del fitxer.
# Amb les lectures següents i llindar 25.0 s'espera ["T2", "T3"].
# Amb només capçalera s'espera []. El valor igual al llindar s'inclou.
lectures = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T2", "valor": 25.0, "unitat": "°C"},
    {"sensor": "T3", "valor": 26.0, "unitat": "°C"},
]

def sensors_en_alerta(ruta, llindar):

    noms = []

    with open(ruta, "r", encoding="utf-8", newline="") as fitxer:

        lector = csv.DictReader(fitxer) #lee el CSV como un diccionario

        for fila in lector: #recorre cada fila del archivo
            if float(fila["valor"]) >= llindar: #Obtiene el valor de la columna valor y lo compara con el llindar
                noms.append(fila["sensor"])

    return noms

# Exercici 3 - Intermedi - Anada i tornada
# Implementa desar_lectures(ruta, lectures) i recuperar_lectures(ruta).
# Fes servir DictWriter/DictReader i la capçalera sensor,valor,unitat.
# Les entrades són diccionaris vàlids i els valors recuperats han de ser float.
# La llista següent s'ha de recuperar igual, incloent-hi la coma del nom.
# Una llista buida s'ha de recuperar com [], amb capçalera al fitxer.
lectures_amb_coma = [
    {"sensor": "Sala, nord", "valor": 19.5, "unitat": "°C"},
]

def desar_lectures(ruta,lectures):
        with open(ruta, "w", encoding="utf-8", newline="") as fitxer: #lo abrimos en modo lectura

            escriptor = csv.DictWriter(  #Aquí utilizamos DictWriter porque nuestros datos son diccionarios.
            fitxer,
            fieldnames=["sensor", "valor", "unitat"] #fieldnames indica qué columnas queremos y en qué orden.
            )

            escriptor.writeheader() #escribimos la cabecera

            escriptor.writerows(lectures) #Guarda todos los diccionarios de la lista como filas.

def recuperar_lectures(ruta):

    with open(ruta, "r", encoding="utf-8", newline="") as fitxer:

        lector = csv.DictReader(fitxer) #Recuerda que DictReader convierte cada fila en un diccionario.

        lectures = list(lector) #Guardamos todas las filas en una lista

    for lectura in lectures:
        lectura["valor"] = float(lectura["valor"]) #cuando leemos un CSV, sus valores llegan como textos (str), por eso hay que convertirlo

    return lectures

# Exercici 4 - Repte opcional - Capçalera incorrecta
# Implementa llegir_amb_capcalera_validada(ruta).
# Exigeix exactament sensor,valor,unitat en aquest ordre.
# Si falta la capçalera o és diferent, genera ValueError.
# Amb capçalera correcta, retorna una llista de diccionaris amb valor float.
# Per simplificar, les files posteriors a la capçalera són completes i vàlides.
# Entrada "nom,valor\nT1,20\n" genera ValueError.
# Entrada "sensor,valor,unitat\n" retorna []. Fitxer buit genera ValueError.
capcalera_incorrecta = "nom,valor\nT1,20\n"
