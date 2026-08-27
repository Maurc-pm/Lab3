import random


def bubble_sort(lista):
    # Inicializa los contadores de comparaciones e intercambios.
    comparaciones = 0
    intercambios = 0

    # Obtiene la cantidad de elementos de la lista.
    n = len(lista)

    # Ejecuta n - 1 recorridos para ordenar toda la lista.
    for i in range(n - 1):
        # Compara elementos vecinos hasta la parte ya ordenada.
        for j in range(0, n-i-1):
            # Registra cada comparación entre dos elementos.
            comparaciones += 1

            # Si están en orden incorrecto, intercambia sus posiciones.
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
                # Registra cada intercambio realizado.
                intercambios += 1

        # Muestra el estado de la lista al terminar el recorrido.
        
        print(f"\nLista después del recorrido {i + 1}:")
        print(lista)

    # Devuelve la lista ordenada y las cantidades registradas.
    print('\n')
    print(f"Comparaciones: {comparaciones}")
    print(f"Intercambios: {intercambios}")


def main():
    # Genera una lista de 20 números enteros aleatorios.
    datos = [random.randint(1, 100) for _ in range(20)]

    # Muestra la lista antes de ordenar.
    print("Lista original:")
    print(datos)

    # Conserva una copia para ordenar sin modificar la lista original.
    lista = datos.copy()

    # Ordena la copia y recibe los contadores de operaciones.
    bubble_sort(lista)

    print('\n')

    # Muestra el resultado final y los contadores.
    print("Lista despues de ordenar:")
    print(lista)

if __name__ == "__main__":
    main()



