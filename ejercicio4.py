import random
import time
import matplotlib.pyplot as plt
import seaborn as sns


def insertion_sort(arr):
    for j in range(1, len(arr)):
        key = arr[j]
        i = j - 1
        while i >= 0 and arr[i] > key:
            arr[i + 1] = arr[i]
            i -= 1
        arr[i + 1] = key
    return arr


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def medir_tiempo(n):
    arr = list(range(n))
    random.shuffle(arr)
    arr1 = arr.copy()

    inicio = time.time()
    insertion_sort(arr)
    fin = time.time()

    inicio2 = time.time()
    merge_sort(arr1)
    fin2 = time.time()

    t_insertion = fin - inicio
    t_merge = fin2 - inicio2

    print(f"n={n} | Insertion Sort: {t_insertion:.6f}s | Merge Sort: {t_merge:.6f}s")
    return t_insertion, t_merge


if __name__ == "__main__":
    datos = [10, 50, 100, 500, 1000, 5000]
    tiempos_insertion = []
    tiempos_merge = []

    for n in datos:
        t_ins, t_mer = medir_tiempo(n)
        tiempos_insertion.append(t_ins)
        tiempos_merge.append(t_mer)

    sns.lineplot(x=datos, y=tiempos_insertion, label="Insertion Sort", marker="o")
    sns.lineplot(x=datos, y=tiempos_merge, label="Merge Sort", marker="o")
    plt.xlabel("Tamaño de entrada (N)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title("Comparación experimental: Merge Sort vs Insertion Sort")
    plt.grid()
    plt.show()