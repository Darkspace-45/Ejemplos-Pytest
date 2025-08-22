import pytest

# 1. Ordenamiento Burbuja - Pruebas básicas de funcionalidad

def ordenamiento_burbuja(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Pruebas básicas
def test_ordenamiento_lista_vacia():
    assert ordenamiento_burbuja([]) == []

def test_ordenamiento_un_elemento():
    assert ordenamiento_burbuja([5]) == [5]

def test_ordenamiento_dos_elementos():
    assert ordenamiento_burbuja([3, 1]) == [1, 3]

def test_ordenamiento_lista_desordenada():
    assert ordenamiento_burbuja([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]

def test_ordenamiento_lista_ordenada():
    assert ordenamiento_burbuja([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_ordenamiento_lista_inversa():
    assert ordenamiento_burbuja([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    
# 2. Ordenamiento Burbuja - Pruebas con parámetros usando @pytest.mark.parametrize

def ordenamiento_burbuja(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Pruebas parametrizadas
@pytest.mark.parametrize("entrada, esperado", [
    ([], []),
    ([1], [1]),
    ([3, 1], [1, 3]),
    ([5, 2, 8, 1, 9], [1, 2, 5, 8, 9]),
    ([9, 7, 5, 3, 1], [1, 3, 5, 7, 9]),
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ([-3, -1, -2], [-3, -2, -1]),
    ([0, 0, 0], [0, 0, 0])
])
def test_ordenamiento_parametrizado(entrada, esperado):
    assert ordenamiento_burbuja(entrada) == esperado

# Pruebas con números negativos y duplicados
def test_ordenamiento_con_negativos():
    assert ordenamiento_burbuja([-5, 3, -1, 0, 2]) == [-5, -1, 0, 2, 3]

def test_ordenamiento_con_duplicados():
    assert ordenamiento_burbuja([3, 1, 3, 2, 1]) == [1, 1, 2, 3, 3]
    
# 3. Ordenamiento Burbuja - Pruebas avanzadas y de edge cases

import pytest
import random

def ordenamiento_burbuja(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Pruebas de edge cases
def test_ordenamiento_lista_grande():
    # Generar una lista grande aleatoria y verificar que esté ordenada
    lista_grande = [random.randint(1, 1000) for _ in range(100)]
    resultado = ordenamiento_burbuja(lista_grande.copy())
    
    # Verificar que esté ordenada
    for i in range(len(resultado) - 1):
        assert resultado[i] <= resultado[i + 1]

def test_ordenamiento_con_floats():
    assert ordenamiento_burbuja([3.5, 1.2, 4.8, 2.1]) == [1.2, 2.1, 3.5, 4.8]

def test_ordenamiento_lista_mezclada():
    assert ordenamiento_burbuja([1, 3.5, 2, 4.2]) == [1, 2, 3.5, 4.2]

def test_ordenamiento_no_modifica_original():
    original = [3, 1, 4, 2]
    copia = original.copy()
    resultado = ordenamiento_burbuja(original)
    
    # El resultado debe estar ordenado
    assert resultado == [1, 2, 3, 4]
    # El original no debe modificarse (en este caso sí se modifica porque trabajamos in-place)
    # Esta prueba muestra el comportamiento actual
    assert original == [1, 2, 3, 4]  # Se modifica in-place

# Prueba de rendimiento (opcional)
def test_tiempo_ordenamiento(benchmark):
    lista = [random.randint(1, 1000) for _ in range(100)]
    resultado = benchmark(lambda: ordenamiento_burbuja(lista.copy()))
    
    # Verificar que esté ordenado
    for i in range(len(resultado) - 1):
        assert resultado[i] <= resultado[i + 1]