import math

# Precio base de la entrada de cine
PRECIO_BASE_ENTRADA = 10

def calcular_descuento_cine(cantidad_entradas):
    """
    Calcula el descuento aplicable y el precio total de las entradas al cine.
    Aplica 15% para 3+ entradas, 25% para 5+ entradas.
    """
    if cantidad_entradas < 3:
        descuento_porcentaje = 0
    elif cantidad_entradas < 5:
        descuento_porcentaje = 0.15  # 15%
    else:  # 5 o más
        descuento_porcentaje = 0.25  # 25%

    precio_total_sin_descuento = cantidad_entradas * PRECIO_BASE_ENTRADA
    monto_descuento = precio_total_sin_descuento * descuento_porcentaje
    precio_final = precio_total_sin_descuento - monto_descuento

    print(f"\n✅ Resumen de Compra:")
    print(f"   Cantidad de entradas: {cantidad_entradas}")
    print(f"   Precio base por entrada: ${PRECIO_BASE_ENTRADA:.2f}")
    print(f"   Descuento aplicado: {int(descuento_porcentaje * 100)}%")
    print(f"   Monto del descuento: ${monto_descuento:.2f}")
    print(f"   💰 Precio Total a Pagar: ${precio_final:.2f}")
    return precio_final

def calcular_area_triangulo(lado):
    """
    Calcula el área de un triángulo equilátero usando la fórmula:
    Área = (sqrt(3) * lado^2) / 4
    """
    try:
        # Fórmula: (raiz(3) * lado * lado) / 4
        area = (math.sqrt(3) * lado * lado) / 4
        print(f"\n✅ El área del triángulo equilátero con lado {lado} es: {area:.4f} unidades cuadradas.")
        return area
    except ValueError:
        # Este error solo ocurriría si math.sqrt() recibiera un número negativo
        print("\n❌ Error: El lado debe ser un número positivo.")
        return None

def mostrar_menu():
    """Muestra el menú de opciones y solicita la selección del usuario."""
    print("\n" + "="*40)
    print("      💼 MENÚ PINGÜE SOFT 🐧      ")
    print("="*40)
    print("1. Calcular descuento por entradas al cine")
    print("2. Calcular área de un triángulo equilátero")
    print("3. Salir del menú")
    print("-" * 40)
    
    opcion = input("➡ Ingrese su opción (1, 2 o 3): ")
    return opcion

def ejecutar_programa():
    """Función principal que controla el flujo del programa."""
    while True:
        opcion = mostrar_menu()

        if opcion == '1':
            # --- Opción 1: Calcular descuento cine ---
            print("\n--- Opción 1: Descuento Entradas al Cine ---")
            try:
                cantidad = int(input("Ingrese la cantidad de entradas a comprar (número entero positivo): "))
                if cantidad > 0:
                    calcular_descuento_cine(cantidad)
                else:
                    print("❌ Error: La cantidad de entradas debe ser un número entero positivo.")
            except ValueError:
                print("❌ Error: Por favor, ingrese un número entero válido para la cantidad de entradas.")

        elif opcion == '2':
            # --- Opción 2: Calcular área de triángulo equilátero ---
            print("\n--- Opción 2: Área de Triángulo Equilátero ---")
            try:
                lado = float(input("Ingrese la longitud del lado del triángulo equilátero (número positivo): "))
                if lado > 0:
                    calcular_area_triangulo(lado)
                else:
                    print("❌ Error: La longitud del lado debe ser un número positivo.")
            except ValueError:
                print("❌ Error: Por favor, ingrese un número válido para la longitud del lado.")

        elif opcion == '3':
            # --- Opción 3: Salir ---
            print("\n👋 Gracias por usar Pingüe Soft. ¡Hasta pronto!")
            break
            
        else:
            # --- Opción inválida (Validación) ---
            print("\n⚠ Opción inválida. Por favor, ingrese 1, 2 o 3.")

# Ejecución del programa
if __name__ == "_main_":
    ejecutar_programa()