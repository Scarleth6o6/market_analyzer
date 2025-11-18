BUSINESS_RECOMMENDATIONS = {
    'restaurant': {
        'Filipino': {
            'Christmas Season': 'Special Christmas menu with lechon and traditional desserts',
            'Flores de Mayo': 'Flower-themed desserts and special beverages',
            'Independence Day': 'Filipino street food festival'
        },
        'Chinese': {
            'Chinese New Year': 'Prosperity menu with dumplings and whole fish',
            'Mid-Autumn Festival': 'Mooncakes and specialty teas',
            'Dragon Boat Festival': 'Zongzi (sticky rice dumplings) special'
        },
        'South Asian': {
            'Diwali': 'Vegetarian feast with traditional sweets',
            'Holi': 'Colorful drinks and snack specials',
            'Eid al-Fitr': 'Post-fasting celebration menu'
        },
        'Latin American': {
            'Fiestas Patrias': 'Chilean fonda theme - empanadas, anticuchos, and pisco sour specials',
            'Día del Completo': 'Chilean hot dog special with avocado, tomato, and mayo toppings',
            'Día del Churrasco': 'Chilean steak sandwich promotion with traditional toppings',
            'Día de la Empanada': 'Baked empanada specials with pino (beef/onion/olive) filling',
            'Hispanic Heritage Month': 'Month-long Latin American food and culture festival'
        },
        'Ukrainian': {
            'Orthodox Christmas': 'Twelve-dish Christmas Eve supper',
            'Easter': 'Traditional pysanky eggs and Easter bread',
            'Ukrainian Independence Day': 'Varenyky (perogies) and borscht special'
        }
    },
    'entertainment': {
        'Filipino': {
            'Christmas Season': 'Filipino Christmas karaoke with traditional carols',
            'Independence Day': 'Filipino cultural dance performances'
        },
        'South Asian': {
            'Diwali': 'Bollywood music night with light decorations',
            'Holi': 'Outdoor color festival (weather permitting)'
        },
        'Latin American': {
            'Carnaval': 'Samba dance lessons and Latin music night',
            'Cinco de Mayo': 'Mariachi band and folkloric dance'
        },
        'Chinese': {
            'Chinese New Year': 'Lion dance performances and red envelope giveaways',
            'Mid-Autumn Festival': 'Lantern-making workshops and moon gazing'
        }
    },
    'retail': {
        'Chinese': {
            'Chinese New Year': 'Red decorations and lucky envelope displays',
            'Mid-Autumn Festival': 'Lanterns and traditional game sets'
        },
        'Latin American': {
            'Día de los Muertos': 'Sugar skulls and altar decorations',
            'Cinco de Mayo': 'Piñatas and festive decorations'
        },
        'Filipino': {
            'Christmas Season': 'Early Christmas decor (September) and parol lanterns'
        }
    }
}


def generate_business_recommendations(business_type, cultural_events):
    """Generates specific recommendations for a business type"""
    recommendations = []

    business_rules = BUSINESS_RECOMMENDATIONS.get(business_type, {})

    for event_info in cultural_events:
        ethnicity = event_info['ethnicity']
        event_name = event_info['event']

        # Find specific recommendation
        if ethnicity in business_rules and event_name in business_rules[ethnicity]:
            recommendations.append({
                'business_type': business_type,
                'ethnicity': ethnicity,
                'event': event_name,
                'recommendation': business_rules[ethnicity][event_name],
                'priority': event_info['priority'],
                'description': event_info['description']
            })

    return recommendations


def generate_business_recommendations(business_type, cultural_events):
    """Genera recomendaciones específicas para un tipo de negocio"""
    recommendations = []

    business_rules = BUSINESS_RECOMMENDATIONS.get(business_type, {})

    for event_info in cultural_events:
        ethnicity = event_info['ethnicity']
        event_name = event_info['event']

        # Buscar recomendación específica
        if ethnicity in business_rules and event_name in business_rules[ethnicity]:
            recommendations.append({
                'business_type': business_type,
                'ethnicity': ethnicity,
                'event': event_name,
                'recommendation': business_rules[ethnicity][event_name],
                'priority': event_info['priority'],
                'description': event_info['description']
            })

    return recommendations
