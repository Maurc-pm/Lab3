import random
import time
'''
Bubble sort
Hecho por:
Jose Maurcio Ramirez Chichilla
Saúl Sáenz Vargas

link de github:
https://github.com/Maurc-pm/Lab3.git
'''

def bubble_sort(lista, mostrar_recorridos=True):
    comparaciones = 0
    intercambios = 0
    n = len(lista)

    # Recorre la lista n-1 veces para ordenarla completamente
    for i in range(n - 1):
        # Compara elementos vecinos de izquierda a derecha
        for j in range(0, n-i-1):
            comparaciones += 1

            # Si el elemento actual es mayor que el siguiente, los intercambia
            if lista[j] > lista[j+1]:
                # Intercambia los dos elementos de posicion
                lista[j], lista[j+1] = lista[j+1], lista[j]
                intercambios += 1

        # Si se activo,imprime el progreso del ordenamiento
        if mostrar_recorridos:
            print(f"\nLista despues del recorrido {i + 1}:")
            print(lista)
    return lista, comparaciones, intercambios


# La prueba de 20 numeros random
def bubble_sort_20():
    datos = [random.randint(1, 100) for _ in range(20)]

    print("\nLista original:")
    print(datos)

    lista = datos.copy()
    lista, comparaciones, intercambios = bubble_sort(lista)

    print("\nLista despues de ordenar:")
    print(lista)
    # Muestra cuantas comparaciones e intercambios se realizaron
    print(f"Comparaciones: {comparaciones}")
    print(f"Intercambios: {intercambios}")

def main():
    # Pide al usuario si desea ejecutar la prueba pequena de 20 numeros
    while True:
        respuesta = input(
            "¿Desea ejecutar la prueba pequeña de 20 numeros? (y/n): "
        ).strip().lower()
        if respuesta in ("y", "n"):
            break
        print("Respuesta no válida. Escriba (y) para si o (n) para no.")

    if respuesta == "y":
        bubble_sort_20()
 #------------------------------------------------------------------------------
    # Prueba 1: 
    tamanos = [100, 500, 1000, 5000]

    print("\nTiempo de Bubble Sort para listas aleatorias:")
    for tamano in tamanos:
        datos = random.sample(range(1, 10000), tamano)
        inicio = time.perf_counter()

        bubble_sort(datos.copy(), mostrar_recorridos=False)
        fin = time.perf_counter()
        # Muestra el tiempo de ejecucion con 4 decimales
        print(f"{tamano} elementos: {fin - inicio:.4f} segundos")

    # Prueba 2: 
    listas = {
        "Caso A - Lista aleatoria": random.sample(range(1, 10000), 1000),
        "Caso B - Lista ordenada": list(range(1000)),
        "Caso C - Lista ordenada inversamente": list(range(1000, 0, -1)),
    }

    print("\nTiempo de Bubble Sort para los tres casos de 1 000 elementos:")
    for nombre, datos in listas.items():
        inicio = time.perf_counter()
        # Ordena una copia de la lista y obtiene comparaciones e intercambios
        lista_ordenada, comparaciones, intercambios = bubble_sort(
            datos.copy(), mostrar_recorridos=False
        )
        fin = time.perf_counter()
        # Muestra el tiempo y las estadisticas 
        print(f"{nombre}: {fin - inicio:.4f} segundos")
        print(f"Comparaciones: {comparaciones}, Intercambios: {intercambios}")
        
if __name__ == "__main__":
    main()



