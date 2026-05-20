# Problema 3: Se requiere una herramienta para auditar el inventario y 
# decidir qué artículos necesitan ser reabastecidos. La información se 
# encuentra en una matriz: [Código Artículo, Nombre, Stock Actual, Stock 
# Mínimo Requerido].
# Requisitos de Desarrollo
# - Matriz: Crear una matriz con al menos 5 artículos.
# - Módulos: Se requiere un módulo (función) para determinar la 
# cantidad exacta a pedir para un artículo.
# - Lógica de Negocio:
# ✓ Si el Stock Actual es menor al Stock Mínimo, la cantidad 
# a pedir es la diferencia (Mínimo Requerido - Stock Actual).
# ✓ Si el Stock Actual es suficiente (mayor o igual al Mínimo), 
# la cantidad a pedir es cero.
# - Salida: Imprimir una lista de pedidos que muestre el nombre del 
# artículo y la cantidad exacta que debe ser solicitada

# Matriz de datos con 5 artículos
# Formato: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A01", "Arroz 1kg", 45, 50],
    ["A02", "Aceite 1L", 12, 10],
    ["A03", "Frijol 500g", 8, 20],
    ["A04", "Azúcar 1kg", 30, 30],
    ["A05", "Leche 1L", 5, 15]
]

#Módulo para calcular la cantidad exacta a pedir
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0 #si el stok es igual o mayor al mínimo, no se necesita pedir nada y debe arrojar 0

# Función para procesar todo el inventario e imprimir el informe
def generar_informe_pedidos(matriz_inventario):
   
    print(f"{'ARTÍCULO            '} | {'CANTIDAD A SOLICITAR'}")

    
    # Recorremos la matriz fila por fila
    for articulo in matriz_inventario:
        #comienza desde la uno ya que no se requiere validar el código del artículo que corresponde a la posición 0
        nombre = articulo[1]  
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Llamamos al módulo de cálculo
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        # Imprimimos el resultado formateado
        print(f"{nombre:<20} | {cantidad_pedir} unidades")

# 4. Ejecución del programa
if __name__ == "__main__":
    generar_informe_pedidos(inventario)