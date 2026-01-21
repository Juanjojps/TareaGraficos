import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
from base64 import b64encode

# Crear carpeta salida
if not os.path.exists('salida'):
    os.makedirs('salida')

# Leer datos
df = pd.read_csv('Alimentacion.csv', sep=';', decimal=',')

# Asignar meses
df['MES'] = (df.index % 12) + 1

# CÁLCULOS TAREA 3
total_unidades = df['VECESCOMPRA'].sum()
total_importe = df['IMPORTE'].sum()
media_unidades = df['VECESCOMPRA'].mean()
comercial_mayor_importe = df.groupby('SUPERMERCADO')['IMPORTE'].sum().sort_values(ascending=False)
comercial_top = comercial_mayor_importe.index[0]
importe_top = comercial_mayor_importe.iloc[0]

# GENERAR GRÁFICOS TAREA 4
# Gráfico 1 - Líneas
unidades_por_mes = df.groupby('MES')['VECESCOMPRA'].sum().sort_index()
plt.figure(figsize=(10, 6))
plt.plot(unidades_por_mes.index, unidades_por_mes.values, marker='o', linewidth=2, color='#2E86AB')
plt.xlabel('Mes', fontweight='bold')
plt.ylabel('Unidades Vendidas', fontweight='bold')
plt.title('Evolución de Unidades Vendidas por Mes')
plt.xticks(range(1, 13), ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'])
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('salida/grafico_lineas_unidades.png', dpi=300)
plt.close()

# Gráfico 2 - Barras
importe_por_comercial = df.groupby('SUPERMERCADO')['IMPORTE'].sum().sort_values(ascending=False)
plt.figure(figsize=(12, 6))
plt.bar(importe_por_comercial.index, importe_por_comercial.values, color='#A23B72', edgecolor='black')
plt.xlabel('Supermercado', fontweight='bold')
plt.ylabel('Importe Total (€)', fontweight='bold')
plt.title('Importe Total por Comercial')
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('salida/grafico_barras_importe.png', dpi=300)
plt.close()

# Gráfico 3 - Sector
unidades_por_comercial = df.groupby('SUPERMERCADO')['VECESCOMPRA'].sum()
plt.figure(figsize=(10, 8))
colors = plt.cm.Set3(np.linspace(0, 1, len(unidades_por_comercial)))
plt.pie(unidades_por_comercial.values, labels=unidades_por_comercial.index, autopct='%1.1f%%', colors=colors)
plt.title('Reparto de Unidades Vendidas por Comercial')
plt.tight_layout()
plt.savefig('salida/grafico_sector_unidades.png', dpi=300)
plt.close()

# GENERAR HTML FINAL TAREA 5
html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Informe Final - Análisis de Ventas</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f5f5f5;
            padding: 20px;
            line-height: 1.6;
        }}
        
        .contenedor {{
            max-width: 1200px;
            margin: 0 auto;
            background-color: white;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            padding: 40px;
        }}
        
        header {{
            text-align: center;
            margin-bottom: 40px;
            border-bottom: 3px solid #2E86AB;
            padding-bottom: 20px;
        }}
        
        h1 {{
            color: #2E86AB;
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .subtitulo {{
            color: #666;
            font-size: 1.1em;
            font-style: italic;
        }}
        
        .introduccion {{
            background-color: #f0f7ff;
            padding: 20px;
            border-left: 4px solid #2E86AB;
            margin-bottom: 40px;
            border-radius: 4px;
        }}
        
        .introduccion p {{
            color: #333;
            font-size: 1em;
            line-height: 1.8;
        }}
        
        .seccion {{
            margin-bottom: 50px;
        }}
        
        h2 {{
            color: #2E86AB;
            font-size: 1.8em;
            margin-bottom: 20px;
            border-bottom: 2px solid #A23B72;
            padding-bottom: 10px;
        }}
        
        .metricas {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .metrica {{
            background-color: #f9f9f9;
            padding: 20px;
            border-radius: 6px;
            border-left: 4px solid #A23B72;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }}
        
        .metrica-titulo {{
            color: #666;
            font-size: 0.9em;
            text-transform: uppercase;
            margin-bottom: 10px;
        }}
        
        .metrica-valor {{
            color: #2E86AB;
            font-size: 2em;
            font-weight: bold;
        }}
        
        .grafico {{
            text-align: center;
            margin: 30px 0;
        }}
        
        .grafico img {{
            max-width: 100%;
            height: auto;
            border-radius: 6px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .grafico-titulo {{
            color: #333;
            font-size: 1.2em;
            margin-bottom: 15px;
            font-weight: bold;
        }}
        
        footer {{
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            color: #999;
            font-size: 0.9em;
        }}
    </style>
</head>
<body>
    <div class="contenedor">
        <header>
            <h1>📊 Informe Final - Análisis de Ventas</h1>
            <p class="subtitulo">Análisis de datos de compras en supermercados</p>
        </header>
        
        <section class="introduccion">
            <p>
                Este informe presenta un análisis completo de los datos de ventas recopilados. 
                Se incluyen cálculos agregados mediante Pandas y visualizaciones de datos utilizando Matplotlib. 
                Los gráficos muestran la evolución temporal, la distribución por comercial y el análisis comparativo de importes.
            </p>
        </section>
        
        <section class="seccion">
            <h2>📈 Métricas Principales (Tarea 3)</h2>
            <div class="metricas">
                <div class="metrica">
                    <div class="metrica-titulo">Total de Unidades Vendidas</div>
                    <div class="metrica-valor">{total_unidades:.0f}</div>
                </div>
                <div class="metrica">
                    <div class="metrica-titulo">Total de Importe</div>
                    <div class="metrica-valor">{total_importe:.2f}€</div>
                </div>
                <div class="metrica">
                    <div class="metrica-titulo">Media de Unidades</div>
                    <div class="metrica-valor">{media_unidades:.2f}</div>
                </div>
                <div class="metrica">
                    <div class="metrica-titulo">Comercial Top</div>
                    <div class="metrica-valor">{comercial_top}</div>
                </div>
            </div>
        </section>
        
        <section class="seccion">
            <h2>📊 Gráficos de Análisis (Tarea 4)</h2>
            
            <div class="grafico">
                <div class="grafico-titulo">Gráfico 1: Evolución de Unidades Vendidas por Mes</div>
                <img src="grafico_lineas_unidades.png" alt="Gráfico de líneas">
            </div>
            
            <div class="grafico">
                <div class="grafico-titulo">Gráfico 2: Importe Total por Comercial</div>
                <img src="grafico_barras_importe.png" alt="Gráfico de barras">
            </div>
            
            <div class="grafico">
                <div class="grafico-titulo">Gráfico 3: Reparto de Unidades por Comercial</div>
                <img src="grafico_sector_unidades.png" alt="Gráfico de sector">
            </div>
        </section>
        
        <footer>
            <p>Informe generado automáticamente con Python, Pandas y Matplotlib</p>
            <p>Fecha: 21 de Enero de 2026</p>
        </footer>
    </div>
</body>
</html>
"""

# Guardar HTML
with open('salida/informe_final.html', 'w', encoding='utf-8') as f:
    f.write(html)

#Abrir en navegador
import webbrowser
webbrowser.open('file://' + os.path.realpath('salida/informe_final.html'))

print("✓ Informe final generado: salida/informe_final.html")
print(f"✓ Total de unidades: {total_unidades:.0f}")
print(f"✓ Total de importe: {total_importe:.2f}€")
print(f"✓ Media de unidades: {media_unidades:.2f}")
print(f"✓ Comercial top: {comercial_top}")