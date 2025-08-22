import pytest

def busqueda_lineal(arr, objetivo):
    for i in range(len(arr)):
        if arr[i] == objetivo:
            return i
    return -1

# Pruebas para búsqueda lineal
def test_busqueda_lineal_elemento_existente():
    arr = [4, 5, 3, 8, 9]
    assert busqueda_lineal(arr, 9) == 4
    assert busqueda_lineal(arr, 4) == 0
    assert busqueda_lineal(arr, 3) == 2

def test_busqueda_lineal_elemento_no_existente():
    arr = [4, 5, 3, 8, 9]
    assert busqueda_lineal(arr, 10) == -1
    assert busqueda_lineal(arr, 1) == -1
    assert busqueda_lineal(arr, 6) == -1

def test_busqueda_lineal_casos_especiales():
    # Lista vacía
    assert busqueda_lineal([], 5) == -1
    
    # Un elemento
    assert busqueda_lineal([5], 5) == 0
    assert busqueda_lineal([5], 3) == -1
    
    # Elementos duplicados (debe encontrar el primero)
    assert busqueda_lineal([2, 5, 2, 8], 2) == 0
    
    
    import pytest

def busqueda_binaria_iterativa(arr, objetivo):
    izq, der = 0, len(arr) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if arr[medio] == objetivo: 
            return medio
        elif arr[medio] < objetivo: 
            izq = medio + 1
        else: 
            der = medio - 1
    return -1

# Pruebas para búsqueda binaria iterativa
def test_busqueda_binaria_iterativa_elemento_existente():
    arr = [1, 3, 5, 7, 9, 11, 13]
    assert busqueda_binaria_iterativa(arr, 1) == 0
    assert busqueda_binaria_iterativa(arr, 7) == 3
    assert busqueda_binaria_iterativa(arr, 13) == 6

def test_busqueda_binaria_iterativa_elemento_no_existente():
    arr = [1, 3, 5, 7, 9, 11, 13]
    assert busqueda_binaria_iterativa(arr, 0) == -1
    assert busqueda_binaria_iterativa(arr, 8) == -1
    assert busqueda_binaria_iterativa(arr, 15) == -1

def test_busqueda_binaria_iterativa_casos_especiales():
    # Lista vacía
    assert busqueda_binaria_iterativa([], 5) == -1
    
    # Un elemento
    assert busqueda_binaria_iterativa([5], 5) == 0
    assert busqueda_binaria_iterativa([5], 3) == -1
    
    # Lista par de elementos
    assert busqueda_binaria_iterativa([1, 2, 3, 4], 3) == 2
    assert busqueda_binaria_iterativa([1, 2, 3, 4], 1) == 0
    
    import pytest

def busqueda_binaria_recursiva(arr, objetivo, izq=None, der=None):
    if izq is None:
        izq = 0
    if der is None:
        der = len(arr) - 1
    if izq > der:
        return -1
    medio = (izq + der) // 2
    if arr[medio] == objetivo:
        return medio
    elif arr[medio] < objetivo:
        return busqueda_binaria_recursiva(arr, objetivo, medio + 1, der)
    else:
        return busqueda_binaria_recursiva(arr, objetivo, izq, medio - 1)

# Pruebas para búsqueda binaria recursiva
def test_busqueda_binaria_recursiva_elemento_existente():
    arr = [2, 4, 6, 8, 10, 12, 14]
    assert busqueda_binaria_recursiva(arr, 2) == 0
    assert busqueda_binaria_recursiva(arr, 8) == 3
    assert busqueda_binaria_recursiva(arr, 14) == 6

def test_busqueda_binaria_recursiva_elemento_no_existente():
    arr = [2, 4, 6, 8, 10, 12, 14]
    assert busqueda_binaria_recursiva(arr, 1) == -1
    assert busqueda_binaria_recursiva(arr, 9) == -1
    assert busqueda_binaria_recursiva(arr, 15) == -1

def test_busqueda_binaria_recursiva_casos_especiales():
    # Lista vacía
    assert busqueda_binaria_recursiva([], 5) == -1
    
    # Un elemento
    assert busqueda_binaria_recursiva([7], 7) == 0
    assert busqueda_binaria_recursiva([7], 2) == -1
    
    # Límites del array
    arr = [1, 2, 3, 4, 5]
    assert busqueda_binaria_recursiva(arr, 1) == 0
    assert busqueda_binaria_recursiva(arr, 5) == 4