import random
'''
Bubble sort
Hecho por:
Jose Maurcio Ramirez Chichilla
Saúl Sáenz Vargas

link de github:
https://github.com/Maurc-pm/Lab3.git
'''



def bubble_sort(lista):
    comparaciones = 0
    intercambios = 0
    n = len(lista)

    # Ejecuta n - 1 recorridos para ordenar toda la lista
    for i in range(n - 1):
        # Compara elementos que estan al lado hasta la parte ya ordenada
        for j in range(0, n-i-1):
            # Registra cada comparación entre dos elementos
            comparaciones += 1

            # Si estan en orden incorrecto, intercambia sus posiciones
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
                # Registra cada intercambio realizado
                intercambios += 1

        # Muestra el estado de la lista al terminar el recorrido
        
        print(f"\nLista despues del recorrido {i + 1}:")
        print(lista)

    return lista, comparaciones, intercambios


def main():
    datos = [random.randint(1, 100) for _ in range(20)]

    print("Lista original:")
    print(datos)

    #Se hace una copia
    lista = datos.copy()
    lista, comparaciones, intercambios = bubble_sort(lista)


    print("\nLista original:")
    print(datos)
    print("Lista despues de ordenar:")
    print(lista)
    print('\n')
    print(f"Comparaciones: {comparaciones}")
    print(f"Intercambios: {intercambios}")

if __name__ == "__main__":
    main()



