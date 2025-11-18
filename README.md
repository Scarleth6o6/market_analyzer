# Market Analyzer

A comprehensive market analysis system that identifies business opportunities based on demographic data and cultural events. Originally developed for analyzing market opportunities in Edmonton, Alberta, but designed to be reusable for any location.

## 🚀 Features

- **Demographic Analysis**: Process real census data to understand community composition
- **Cultural Calendar**: Track cultural and religious events throughout the year  
- **Business Recommendations**: Generate specific recommendations for different business types
- **Power BI Integration**: Ready-to-use dashboards for data visualization
- **Multi-industry Support**: Restaurants, entertainment, retail, and more

## 📁 Project Structure

```
MARKET_ANALYZER/
├── 📁 business/
│ └── recommendation_engine.py # Motor de recomendaciones
├── 📁 core/
│ └── analyzer.py # Núcleo del sistema de análisis
├── 📁 cultural_calendar/
│ └── cultural_calendar.py # Gestión de eventos culturales
├── 📁 data/
│ ├── 📁 processed/ # Datos procesados
│ │ ├── powerbi_demographics.csv
│ │ ├── powerful_opportunities.csv
│ │ ├── powerful_september_events.csv
│ │ └── powerful_timeline.csv
│ └── 📁 raw/ # Datos brutos
│ ├── ages_edmonton_analizable.csv
│ ├── etnias_edmonton_analizable.csv
│ └── religion_edmonton_analizable.csv
├── 📁 demographics/
│ ├── census_connector.py # Conexión a datos censales
│ └── profiler.py # Perfilado demográfico
└── 📁 pipeline_power_bi/
├── market_analysis_edmonton.pbix # Dashboard Power BI
└── test_import.py 
```

## 🛠️ Installation

1. **Clone the repository**:
```bash
git clone https://github.com/Scarleth6o6/market_analyzer.git
cd market-analyzer
```
2. **Install dependencies**:
```bash 
pip install pandas matplotlib
```
## 💡 Quick Start
### Basic Usage
``` python
from market_analyzer.core.analyzer import full_market_analysis

# Analyze market opportunities for entertainment businesses in Edmonton
result = full_market_analysis("Edmonton", "entertainment", target_month=9)

print(f"Identified {len(result['recommendations'])} opportunities")
for rec in result['recommendations']:
    print(f"- {rec['ethnicity']}: {rec['recommendation']}")
```
## Power BI Integration 
1. Open `pipeline_power_bi/market_analysis_edmonton.pbix` in Power BI  desktop

2. Refresh data sources to update with latest analysis

3. Use interactive filters to explore opportunities by ethnicity, month, and business type

## 📊 Sample Insights
Based on Edmonton 2021 Census data, the system identifies opportunities like:

- Filipino community (70K+): Christmas season events starting September

- South Asian community (115K+): Diwali festival celebrations in October-November

- Chinese community (60K+): Lunar New Year events in January-February

## 🔧 Customization
### Adding New Business Types
Edit `business/recommendation_engine.py`:
```python
BUSINESS_RECOMMENDATIONS['cafe'] = {
    'Filipino': {
        'Christmas Season': 'Special holiday coffee blends'
    }
}
```
### Expanding Cultural Events
Edit `cultural_calendar/cultural_calendar.py`:
```python
CULTURAL_EVENTS['NewCommunity'] = [
    {'name': 'New Festival', 'months': [1, 2], 'description': 'Description'}
]
```

## 🎯 Use Cases
- Restaurants: Seasonal menus for cultural celebrations

- Entertainment Venues: Themed events for different communities

- Retail Stores: Seasonal product offerings and promotions

- Event Planners: Cultural festival planning and coordination

## 📈 Data Sources
- Statistics Canada 2021 Census Data

- Edmonton Open Data Portal

- Cultural community calendars

## 🤝 Contributing
1. Fork the project

2. Create a feature branch (git checkout -b feature/amazing-feature)

3. Commit changes (git commit -m 'Add amazing feature')

4. Push to branch (git push origin feature/amazing-feature)

5. Open a Pull Request

## 📝 License
This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments
- Statistics Canada for census data access

- City of Edmonton Open Data program

- Cultural community organizations for event information