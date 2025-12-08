from market_analyzer.demographics.profiler import get_demographic_profile, analyze_demographic_opportunities
from market_analyzer.cultural_calendar.cultural_calendar import find_events_for_opportunities
from market_analyzer.business.recommendation_engine import generate_business_recommendations
from market_analyzer.cultural_calendar.cultural_calendar import generate_timeline_data
import pandas as pd

def export_for_powerbi(demographic_profile, opportunities, events_timeline, monthly_events):
    """Exporta datos para visualización en Power BI"""
    
    # 1. Datos demográficos
    df_demo = pd.DataFrame([
        {'Ethnicity': k, 'Percentage': v, 'Population': v * demographic_profile['total_population']}
        for k, v in demographic_profile['ethnic_composition'].items()
    ])
    
    # 2. Oportunidades de negocio
    df_opps = pd.DataFrame(opportunities)
    
    # 3. Timeline completo de eventos (para calendario anual)
    df_timeline = events_timeline
    
    # 4. Eventos del mes específico con recomendaciones
    df_monthly_events = pd.DataFrame(monthly_events)
    
    # Exportar a CSV
    df_demo.to_csv('data/processed/powerbi_demographics.csv', index=False)
    df_opps.to_csv('data/processed/powerbi_opportunities.csv', index=False)
    df_timeline.to_csv('data/processed/powerbi_timeline.csv', index=False)
    df_monthly_events.to_csv('data/processed/powerbi_september_events.csv', index=False)
    
    print("✅ Archivos para Power BI exportados:")
    print(f"   📊 powerbi_demographics.csv: {len(df_demo)} grupos étnicos")
    print(f"   🎯 powerbi_opportunities.csv: {len(df_opps)} oportunidades")
    print(f"   🗓️ powerbi_timeline.csv: {len(df_timeline)} eventos en timeline")
    print(f"   📅 powerbi_september_events.csv: {len(df_monthly_events)} eventos de septiembre")

if __name__ == "__main__":
    # Obtener perfil y oportunidades
    profile = get_demographic_profile("Edmonton", True)
    opportunities = analyze_demographic_opportunities(profile)
    
    # Generar timeline completo
    events_timeline = generate_timeline_data()  
    
    # Encontrar eventos específicos para Septiembre
    september_events = find_events_for_opportunities(opportunities, target_month=9)
    
    print("🎪 EVENTOS CULTURALES PARA Septiembre:")
    for event in september_events:
        print(f"- {event['ethnicity']}: {event['event']}")
        print(f"  📝 {event['description']}")
        print(f"  🎯 {event['demographic_reason']}")

    # Generar recomendaciones
    rec_room_recommendations = generate_business_recommendations('entertainment', september_events)
    
    print("\n🎪 RECOMENDACIONES PARA THE REC ROOM:")
    for rec in rec_room_recommendations:
        print(f"- {rec['ethnicity']} - {rec['event']}:")
        print(f"  💡 {rec['recommendation']}")
        print(f"  🎯 Prioridad: {rec['priority']}")

    # Exportar para Power BI
    export_for_powerbi(profile, opportunities, events_timeline, september_events)