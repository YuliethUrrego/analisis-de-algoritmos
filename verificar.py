from ejercicio3 import max_subarray_divide_conquer, max_subarray_bruteforce
from ejercicio4 import merge_sort, insertion_sort

# Arreglos personales (documento: 1027740001)
arreglo1 = [1, -1, 2, -7, 7, -4, 1, -1, 1, -1]  # Para subarreglo máximo
arreglo2 = [1, 1, 2, 7, 7, 4, 1, 1, 1, 1]        # Para ordenamiento

print("=" * 55)
print("EJERCICIO 1 - Subarreglo máximo (Divide y vencerás)")
print("=" * 55)
inicio, fin, max_sum = max_subarray_divide_conquer(arreglo1, 0, len(arreglo1) - 1)
print(f"Arreglo:            {arreglo1}")
print(f"Subarreglo máximo:  {arreglo1[inicio:fin+1]}")
print(f"Índices:            [{inicio}, {fin}]")
print(f"Suma máxima:        {max_sum}")

print()
print("=" * 55)
print("EJERCICIO 1 - Subarreglo máximo (Fuerza bruta)")
print("=" * 55)
inicio2, fin2, max_sum2 = max_subarray_bruteforce(arreglo1)
print(f"Arreglo:            {arreglo1}")
print(f"Subarreglo máximo:  {arreglo1[inicio2:fin2+1]}")
print(f"Índices:            [{inicio2}, {fin2}]")
print(f"Suma máxima:        {max_sum2}")

print()
print("=" * 55)
print("EJERCICIO 2 - Merge Sort")
print("=" * 55)
resultado_merge = merge_sort(arreglo2.copy())
print(f"Arreglo original:   {arreglo2}")
print(f"Arreglo ordenado:   {resultado_merge}")

print()
print("=" * 55)
print("EJERCICIO 2 - Insertion Sort")
print("=" * 55)
arr_insercion = arreglo2.copy()
resultado_insertion = insertion_sort(arr_insercion)
print(f"Arreglo original:   {arreglo2}")
print(f"Arreglo ordenado:   {resultado_insertion}")