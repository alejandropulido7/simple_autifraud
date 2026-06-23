import pandas as pd
import numpy as np

# 1. Creamos un diccionario con datos simulados de transacciones financieras
datos_simulados = {
    'id_transferencia': [101, 102, 103, 104, 105],
    'tipo_transaccion': ['TRANSFERENCIA', 'RETIRO', 'DEPOSITO', 'TRANSFERENCIA', 'RETIRO'],
    'monto': [5000.00, 150.00, 1200.00, 95000.00, 45.00],
    'saldo_antes': [5000.00, 300.00, 10.00, 95000.00, 50.00],
    'es_fraude': [0, 0, 0, 1, 0]  # 0 = Legítima, 1 = Fraude imprevisto
}

# 2. PANDAS: Convertimos el diccionario en un 'DataFrame' (una tabla estructurada)
df = pd.DataFrame(datos_simulados)

print("--- NUESTRO PRIMER DATASET DE FINANZAS ---")
# df.head() nos permite ver las primeras filas de la tabla
print(df)

# 3. NUMPY: Hacemos operaciones matemáticas rápidas sobre las columnas
montos_como_array = df['monto'].to_numpy() # Convertimos la columna a un arreglo numérico de NumPy
monto_promedio = np.mean(montos_como_array)
monto_maximo = np.max(montos_como_array)

print("\n--- MÉTRICAS ESTADÍSTICAS RÁPIDAS ---")
print(f"Monto promedio analizado: ${monto_promedio:,.2f}")
print(f"Monto máximo sospechoso detectado: ${monto_maximo:,.2f}")

# 4. PANDAS: Filtrar datos de forma sencilla
# Busquemos solo las transacciones etiquetadas como fraude
fraudes = df[df['es_fraude'] == 1]
print("\n--- TRANSACCIONES DE FRAUDE ENCONTRADAS ---")
print(fraudes)