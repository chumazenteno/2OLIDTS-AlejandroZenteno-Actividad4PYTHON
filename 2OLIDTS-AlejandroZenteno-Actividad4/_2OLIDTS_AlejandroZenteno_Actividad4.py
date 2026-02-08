def ejecutar_matriz():
    filas = 3
    columnas = 3
    matriz = []

    print("--- Registro de Datos en Matriz (Python) ---")

    # Llenado de la matriz
    for i in range(filas):
        fila_actual = []
        for j in range(columnas):
            valor = float(input(f"Ingresa el valor para [{i}][{j}]: "))
            fila_actual.append(valor)
        matriz.append(fila_actual)

    # Impresión de la matriz
    print("\n--- Contenido de la Matriz ---")
    for fila in matriz:
        for elemento in fila:
            print(f"{elemento:.2f}", end="\t")
        print() # Salto de línea

if __name__ == "__main__":
    ejecutar_matriz()   