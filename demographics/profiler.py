from .census_connector import load_edmonton_census_data

def get_demographic_profile(area_name, use_real_data=True):
    """
    Devuelve perfil demográfico - ahora con datos reales opcionales
    """
    if "edmonton" in area_name.lower() and use_real_data:
        return load_edmonton_census_data()
    else:
        # Fallback a datos hardcodeados originales
        return {
            'total_population': 1000000,
            'age_distribution': {
                '0-14': 0.18,
                '15-24': 0.13,
                '25-44': 0.28,
                '45-64': 0.27,
                '65+': 0.14
            },
            'ethnic_composition': {
                'Filipino': 0.12,
                'Chinese': 0.08,
                'South Asian': 0.07,
                'Black': 0.06,
                'Latin American': 0.04
            },
            'top_neighborhoods': ['Downtown', 'Mill Woods', 'Southgate']
        }


def analyze_demographic_opportunities(demographic_profile):
    """
    Analiza perfil demográfico y sugiere tipos de oportunidades
    """
    opportunities = []

    ethnic_data = demographic_profile['ethnic_composition']
    age_data = demographic_profile['age_distribution']
    total_population = demographic_profile['total_population']

    print("🔍 DEBUG - Grupos étnicos disponibles:", list(ethnic_data.keys()))
    print("🔍 DEBUG - Porcentajes REALES:")
    for ethnicity, percentage in ethnic_data.items():
        print(f"  {ethnicity}: {percentage:.4f} ({percentage*100:.2f}%)")

    # 1. Análisis de diversidad étnica
    for ethnicity, percentage in ethnic_data.items():
        if percentage > 0.05:
            opportunities.append({
                'type': 'cultural_event',
                'ethnicity': ethnicity,
                'reason': f'Comunidad significativa ({percentage*100:.1f}% de población)',
                'priority': 'high' if percentage > 0.1 else 'medium'
            })

    # 2. Análisis de grupos etarios MEJORADO
    age_ranges = {
        'kids_0_14': ['0 to 4', '5 to 9', '10 to 14'],
        'teenagers_15_19': ['15 to 19'],
        'young_adults_20_34': ['20 to 24', '25 to 29', '30 to 34'],
        'adults_35_49': ['35 to 39', '40 to 44', '45 to 49'],
        'mature_adults_50_64': ['50 to 54', '55 to 59', '60 to 64'],
        'seniors_65_plus': ['65 to 69', '70 to 74', '75 to 79', '80 to 84', '85 to 89', '90 to 94', '95 to 99', '100 years and over']
    }

    # Calcular población por rango etario
    age_range_populations = {}

    for range_name, age_groups in age_ranges.items():
        range_population = 0
        for age_group in age_groups:
            if age_group in age_data:
                range_population += age_data[age_group]

        age_range_populations[range_name] = range_population
        range_percentage = range_population / total_population

        # Agregar oportunidades basadas en rangos etarios significativos
        if range_percentage > 0.10:  # Más del 10% de población
            opportunities.append({
                'type': 'generational_event',
                'ethnicity': range_name,
                'reason': f'Alta población en rango {range_name} ({range_percentage*100:.1f}%)',
                'priority': 'high' if range_percentage > 0.20 else 'medium'
            })

    # 3. Oportunidades específicas por combinación etnia-edad
    # Ejemplo: Si hay muchos jóvenes filipinos
    if (age_range_populations.get('young_adults_20_34', 0) / total_population > 0.15 and
            ethnic_data.get('Filipino', 0) > 0.05):
        opportunities.append({
            'type': 'combined_opportunity',
            'ethnicity': 'Filipino_young_adults',
            'reason': 'Comunidad filipina joven significativa',
            'priority': 'high'
        })

    print("🔍 DEBUG - Distribución por rangos etarios:")
    for range_name, population in age_range_populations.items():
        percentage = population / total_population
        print(f"  {range_name}: {population:,} personas ({percentage*100:.1f}%)")

    return opportunities
