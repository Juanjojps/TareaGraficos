import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Leer datos
df = pd.read_csv('Alimentacion.csv', sep=';', decimal=',')

# Asignar meses para simular evolución temporal
df['MES'] = (df.index % 12) + 1

# GRÁFICO 1 - LÍNEAS: Unidades por mes
unidades_por_mes = df.groupby('MES')['VECESCOMPRA'].sum().sort_index()

plt.figure(figsize=(10, 6))
plt.plot(unidades_por_mes.index, unidades_por_mes.values, marker='o', linewidth=2, color='#2E86AB')
plt.xlabel('Mes', fontweight='bold')
plt.ylabel('Unidades Vendidas', fontweight='bold')
plt.title('Evolución de Unidades Vendidas por Mes')
plt.xticks(range(1, 13), ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'])
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('grafico_lineas_unidades.png', dpi=300)
plt.close()

# GRÁFICO 2 - BARRAS: Importe por comercial
importe_por_comercial = df.groupby('SUPERMERCADO')['IMPORTE'].sum().sort_values(ascending=False)

plt.figure(figsize=(12, 6))
plt.bar(importe_por_comercial.index, importe_por_comercial.values, color='#A23B72', edgecolor='black')
plt.xlabel('Supermercado', fontweight='bold')
plt.ylabel('Importe Total (€)', fontweight='bold')
plt.title('Importe Total por Comercial')
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('grafico_barras_importe.png', dpi=300)
plt.close()

# GRÁFICO 3 - SECTOR: Unidades por comercial
unidades_por_comercial = df.groupby('SUPERMERCADO')['VECESCOMPRA'].sum()

plt.figure(figsize=(10, 8))
colors = plt.cm.Set3(np.linspace(0, 1, len(unidades_por_comercial)))
plt.pie(unidades_por_comercial.values, labels=unidades_por_comercial.index, autopct='%1.1f%%', colors=colors)
plt.title('Reparto de Unidades Vendidas por Comercial')
plt.tight_layout()
plt.savefig('grafico_sector_unidades.png', dpi=300)
plt.close()