import sys
import pandas as pd

# Enable UTF-8 output in Windows console.
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Load the scraped data
df = pd.read_csv('staaten_erde.csv')

# Select and rename columns to match requirements
df_clean = df[['Staat oder Gebiet', 'Einwohner 2024[5]', 'Hauptstadt', 'Fläche in km²[6]', 'Einw. pro km²']].copy()
df_clean.columns = ['country', 'inhabitants', 'capital', 'area', 'inhabitants_per_area']

# Remove the first row (Earth total) and rows with missing data
df_clean = df_clean.iloc[2:].reset_index(drop=True)
df_clean = df_clean.dropna(subset=['country', 'capital'])

# Convert columns to appropriate types (handle thousand separators)
df_clean['inhabitants'] = df_clean['inhabitants'].astype(str).str.replace('.', '').str.replace(',', '.').apply(pd.to_numeric, errors='coerce')
df_clean['area'] = df_clean['area'].astype(str).str.replace('.', '').str.replace(',', '.').apply(pd.to_numeric, errors='coerce')
df_clean['inhabitants_per_area'] = df_clean['inhabitants_per_area'].astype(str).str.replace(',', '.').apply(pd.to_numeric, errors='coerce')

# Sort by number of inhabitants (descending)
df_clean = df_clean.sort_values('inhabitants', ascending=False, na_position='last').reset_index(drop=True)

# Display the table
print("\n" + "="*130)
print("World Countries - Statistical Table")
print("="*130)
print(df_clean.head(20).to_string(index=True))
print("\n" + "="*130)
print(f"Total countries/territories: {len(df_clean)}")
print("="*130 + "\n")

# Save to a new CSV file for reference
output_file = 'countries_statistics_table.csv'
df_clean.to_csv(output_file, index=False)
print(f"✓ Table saved to: {output_file}\n")

# Display summary statistics
print("Summary Statistics:")
print(f"  Total inhabitants (worldwide): {df_clean['inhabitants'].sum():,.0f}")
print(f"  Total area (km²): {df_clean['area'].sum():,.0f}")
print(f"  Average inhabitants per km²: {df_clean['inhabitants_per_area'].mean():.2f}")
