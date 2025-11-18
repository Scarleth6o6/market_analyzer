import pandas as pd 
CULTURAL_EVENTS = {
    'Filipino': [
        {'name': 'Christmas Season', 'months': [9, 10, 11, 12],
         'description': 'Extended Christmas celebration starting in September'},
        {'name': 'Flores de Mayo', 'months': [5],
         'description': 'Flower festival honoring the Virgin Mary'},
        {'name': 'Independence Day', 'months': [6],
         'description': 'Philippine Independence Day celebrations'}
    ],
    'Chinese': [
        {'name': 'Chinese New Year', 'months': [1, 2],
         'description': 'Lunar New Year celebrations with family gatherings'},
        {'name': 'Mid-Autumn Festival', 'months': [9],
         'description': 'Mooncake festival celebrating harvest and family unity'},
        {'name': 'Dragon Boat Festival', 'months': [6],
         'description': 'Dragon boat races and zongzi (rice dumplings)'}
    ],
    'South Asian': [
        {'name': 'Diwali', 'months': [10, 11],
         'description': 'Festival of lights celebrating victory of light over darkness'},
        {'name': 'Holi', 'months': [3],
         'description': 'Festival of colors celebrating spring and love'},
        {'name': 'Eid al-Fitr', 'months': [4, 5],
         'description': 'Celebration marking the end of Ramadan fasting'}
    ],
    'Latin American': [
        {'name': 'Día de los Muertos', 'months': [11],
         'description': 'Day of the Dead honoring deceased ancestors'},
        {'name': 'Cinco de Mayo', 'months': [5],
         'description': 'Celebration of Mexican heritage and culture'},
        {'name': 'Carnaval', 'months': [2, 3],
         'description': 'Pre-Lenten festival with parades and celebrations'},
        # NUEVAS CELEBRACIONES CHILENAS/ LATINAS
        {'name': 'Fiestas Patrias', 'months': [9],
         'description': 'Chilean Independence celebrations - fondas, cueca dancing, and traditional food'},
        {'name': 'Día del Completo', 'months': [5],
         'description': 'Chilean hot dog day - loaded hot dogs with avocado, tomato, and mayo'},
        {'name': 'Día del Churrasco', 'months': [6],
         'description': 'Chilean steak sandwich day - traditional steak sandwiches'},
        {'name': 'Día de la Empanada', 'months': [8],
         'description': 'Chilean empanada day - baked empanadas with pino filling'},
        {'name': 'Hispanic Heritage Month', 'months': [9, 10],
         'description': 'Celebration of Hispanic cultures across Latin America'}
    ],
    'Ukrainian': [
        {'name': 'Orthodox Christmas', 'months': [1],
         'description': 'Christmas celebration following Julian calendar'},
        {'name': 'Easter', 'months': [4, 5],
         'description': 'Orthodox Easter with traditional foods and rituals'},
        {'name': 'Ukrainian Independence Day', 'months': [8],
         'description': 'Celebration of Ukrainian state independence'}
    ]
}

def get_cultural_events(ethnicity, month=None):
    """Devuelve festividades para una etnia, opcionalmente filtrado por mes"""
    events = CULTURAL_EVENTS.get(ethnicity, [])
    if month:
        events = [event for event in events if month in event['months']]
    return events

def find_events_for_opportunities(opportunities, target_month=None):
    """Encuentra eventos culturales relevantes para las oportunidades identificadas"""
    relevant_events = []

    for opp in opportunities:
        if opp['type'] == 'cultural_event':
            ethnicity = opp['ethnicity']
            events = get_cultural_events(ethnicity, target_month)

            for event in events:
                relevant_events.append({
                    'ethnicity': ethnicity,
                    'event': event['name'],
                    'description': event['description'],
                    'months': event['months'],
                    'priority': opp['priority'],
                    'demographic_reason': opp['reason']
                })

    return relevant_events

def generate_timeline_data():
    """Genera datos para timeline de eventos por mes"""
    
    timeline_data = []
    
    for ethnicity, events in CULTURAL_EVENTS.items():
        for event in events:
            for month in event['months']:
                timeline_data.append({
                    'Ethnicity': ethnicity,
                    'Event': event['name'],
                    'Month': month,
                    'Description': event['description'],
                    'Event_Type': 'Cultural'
                })
    
    df_timeline = pd.DataFrame(timeline_data)
    
    # Meses en inglés para mejor visualización
    months_english = {
        1: 'January', 2: 'February', 3: 'March', 4: 'April', 
        5: 'May', 6: 'June', 7: 'July', 8: 'August', 
        9: 'September', 10: 'October', 11: 'November', 12: 'December'
    }
    
    df_timeline['Month_Name'] = df_timeline['Month'].map(months_english)
    #df_timeline['Month_Order'] = df_timeline['Month']  # Para ordenar correctamente
    
    print(f"✅ Timeline generado: {len(df_timeline)} eventos culturales")
    
    return df_timeline

if __name__ == "__main__":
    generate_timeline_data()