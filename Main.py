import pandas as pd
import os
import webbrowser

# 1) Leer el archivo csv usando punto y coma como separador y coma decimal
df = pd.read_csv('Alimentacion.csv', sep=';', decimal=',')

# 2) Mostrar las primeras filas
print(df.head())

# 3) Mostrar las columnas disponibles
print(list(df.columns))

#4) Crear tabla
tabla = df.to_html(index=False)

# 5) TAREA 3 - Cálculos de valores agregados usando Pandas

# Total de unidades vendidas (VECESCOMPRA)
total_unidades = df['VECESCOMPRA'].sum()

# Total de importe
total_importe = df['IMPORTE'].sum()

# Media de unidades por venta
media_unidades = df['VECESCOMPRA'].mean()

# Comercial (SUPERMERCADO) con mayor importe total
comercial_mayor_importe = df.groupby('SUPERMERCADO')['IMPORTE'].sum().sort_values(ascending=False)
comercial_top = comercial_mayor_importe.index[0]
importe_top = comercial_mayor_importe.iloc[0]

# Crear tabla de resumen
resumen_datos = {
    'Métrica': ['Total de Unidades Vendidas', 'Total de Importe (€)', 'Media de Unidades por Venta', 'Comercial con Mayor Importe', 'Importe del Comercial Top'],
    'Valor': [f'{total_unidades:.0f}', f'{total_importe:.2f}', f'{media_unidades:.2f}', comercial_top, f'{importe_top:.2f}']
}

df_resumen = pd.DataFrame(resumen_datos)
tabla_resumen = df_resumen.to_html(index=False)

#5) Montamos HTML final
html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Informe</title>
<style>
    body {{ font-family: Arial; margin: 30px; }}
    table {{ border-collapse: collapse; width: 100%; margin: 15px 0; }}
    th, td {{ border: 1px solid #ddd; padding: 8px; }}
    th {{ background: #f2f2f2; }}
    h1 {{ margin-bottom: 0; }}
    p {{ color: #555; margin-top: 5px; }}
</style>
</head>
<body>
<h1>Informe</h1>
<p>Tablas generadas con Pandas (HTML local)</p>
 
  <h2>1) Tabla </h2>
  {tabla}

  <h2>1) Tarea 3 - Cálculo de Valores </h2>
  {tabla_resumen}

</body>
</html>
"""
 
# 6) Guardar el HTML en un archivo
with open('informe_ventas.html', 'w', encoding='utf-8') as f:
    f.write(html)  
# 7) abrir el HTML en el navegador
 
webbrowser.open('file://' + os.path.realpath('informe_ventas.html'))