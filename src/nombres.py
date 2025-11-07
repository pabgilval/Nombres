from collections import namedtuple
import csv

FrecuenciaNombre = namedtuple('FrecuenciaNombre', 'año,nombre,frecuencia,genero')

def leer_frecuencias_nombres(fichero):
    with open(fichero, mode = 'r', encoding = 'utf-8') as f:
        lector = csv.reader(f, delimiter=',')
        next(f)
        frecuencias = []
        for año, nombre, frecuencia, genero in lector:
            año = int(año)
            frecuencia = int(frecuencia)
            
            tupla = FrecuenciaNombre(año, nombre,frecuencia, genero)
            frecuencias.append(tupla)
    
    return frecuencias

def filtrar_por_genero(frecuencias, gen):
    res = []

    for i in frecuencias:
        if i.genero == gen:
            res.append(i)
    
    return res

def calcular_nombres(frecuencias, genero):
    res = set()

    for i in frecuencias:
        if genero is None or i.genero == genero:
            res.add(i.nombre)
    
    return res

def calcular_top_nombres_de_año(frecuencias, año, limite, genero):
    res = []

    #filtrar
    for f in frecuencias:
        if f.año == año and f.genero == genero:
            res.append((f.nombre, f.frecuencia))
    
    #ordenar
    res = sorted(res, key = lambda t: t[1], reverse = True)

    #recortar
    return res[:limite]