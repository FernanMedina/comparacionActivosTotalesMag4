import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# 1. Configuración de parámetros
tickers = ['MSFT', 'GOOGL', 'AAPL', 'META']
años = [2022, 2023, 2024]
activos_totales = pd.DataFrame()

print("Consultando el Balance General (Total Assets)...")

for t in tickers:
    empresa = yf.Ticker(t)
    try:
        # CAMBIO CLAVE: Usamos .balance_sheet en lugar de .financials
        balance = empresa.balance_sheet.loc['Total Assets']
        balance.index = balance.index.year
        
        # Filtramos los años y convertimos a Billones de USD ($B)
        datos_años = balance[balance.index.isin(años)]
        activos_totales[t] = datos_años / 1e9
    except Exception as e:
        print(f"Error al obtener activos de {t}: {e}")

# Ordenamos los años
activos_totales = activos_totales.sort_index()

# 2. Visualización
colores = ['#2C3E50', '#F1C40F', '#95A5A6', '#3498DB'] # Paleta profesional
ax = activos_totales.plot(kind='bar', figsize=(12, 7), width=0.8, color=colores, zorder=3)

plt.title('Activos Totales: Magnitud de Infraestructura y Capital (2022 - 2024)', fontsize=14, fontweight='bold', pad=20)
plt.ylabel('Billones de USD ($B)', fontsize=12)
plt.xlabel('Año Fiscal', fontsize=12)
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.4, zorder=0)
plt.legend(title='Empresas', bbox_to_anchor=(1.05, 1), loc='upper left')

# Añadir etiquetas de valor sobre las barras
for container in ax.containers:
    ax.bar_label(container, fmt='%.0f', padding=3, fontsize=9, fontweight='bold')

plt.tight_layout()
plt.show()

# 3. Resumen en consola
print("\n" + "="*45)
print(f"{'TABLA DE ACTIVOS TOTALES ($B)':^45}")
print("="*45)
print(activos_totales)
print("="*45)