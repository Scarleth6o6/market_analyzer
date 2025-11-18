import pandas as pd

def load_edmonton_census_data():
    """Carga datos reales del censo de Edmonton"""
    
    # Cargar los datos
    df_etnias_combinado = pd.read_csv('data/raw/etnias_edmonton_analizable.csv')
    df_religion_clean = pd.read_csv('data/raw/religion_edmonton_analizable.csv')
    df_ages_distribution = pd.read_csv('data/raw/ages_edmonton_analizable.csv')
    
    # Calcular población total REAL sumando el dataset de edad
    total_population = df_ages_distribution['Population counts'].sum()
    
    print(f"📊 Población total calculada: {total_population:,}")
    
    # Usar los nombres exactos de las columnas del CSV
    age_distribution = df_ages_distribution.groupby('Age groups')['Population counts'].sum()
    
    # CORREGIDO: Calcular porcentajes REALES
    ethnic_composition = {}
    for _, row in df_etnias_combinado.iterrows():
        if 'Poblacion' in row and pd.notna(row['Poblacion']):
            # Dividir entre la población total REAL, no un número fijo
            percentage = row['Poblacion'] / total_population
            ethnic_composition[row['Grupo']] = percentage
            
            # Debugging
            print(f"  {row['Grupo']}: {row['Poblacion']:,} → {percentage:.4f} ({percentage*100:.2f}%)")
    
    return {
        'total_population': total_population,
        'ethnic_composition': ethnic_composition,
        'age_distribution': age_distribution.to_dict(),
        'data_source': 'Statistics Canada 2021 Census'
    }