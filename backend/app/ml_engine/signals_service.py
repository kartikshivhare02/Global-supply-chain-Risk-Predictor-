"""
Weather Telemetry & Geopolitical News NLP Aggregator Service.
Simulates real-world OpenWeatherMap Marine data and GDELT 2.0 event stream ingestion.
"""

from typing import List, Dict, Any

class SignalsService:
    def get_weather_corridors(self) -> List[Dict[str, Any]]:
        return [
            {
                "corridor_id": "CORR-PACIFIC-01",
                "origin_port": "Port of Shanghai (CN-SHA)",
                "destination_port": "Port of Los Angeles (US-LAX)",
                "hazard_type": "Typhoon Trami (Tropical Cyclone)",
                "severity_level": "Severe",
                "wind_speed_knots": 58.5,
                "wave_height_meters": 7.2,
                "estimated_delay_hours": 72.0,
                "affected_routes_count": 48
            },
            {
                "corridor_id": "CORR-ATLANTIC-02",
                "origin_port": "Port of Rotterdam (NL-RTM)",
                "destination_port": "Port of New York (US-NYC)",
                "hazard_type": "North Atlantic Gale Storm",
                "severity_level": "Moderate",
                "wind_speed_knots": 42.0,
                "wave_height_meters": 4.8,
                "estimated_delay_hours": 36.0,
                "affected_routes_count": 29
            },
            {
                "corridor_id": "CORR-PANAMA-03",
                "origin_port": "Port of Colon (PA-COL)",
                "destination_port": "Port of Houston (US-HOU)",
                "hazard_type": "Gatun Lake Drought Draft Restriction",
                "severity_level": "Severe",
                "wind_speed_knots": 14.0,
                "wave_height_meters": 1.2,
                "estimated_delay_hours": 96.0,
                "affected_routes_count": 34
            },
            {
                "corridor_id": "CORR-INDIAN-04",
                "origin_port": "Port of Singapore (SG-SIN)",
                "destination_port": "Port of Hamburg (DE-HAM)",
                "hazard_type": "Southwest Monsoon Swell",
                "severity_level": "Moderate",
                "wind_speed_knots": 35.0,
                "wave_height_meters": 3.9,
                "estimated_delay_hours": 24.0,
                "affected_routes_count": 52
            }
        ]

    def get_geopolitical_news(self) -> List[Dict[str, Any]]:
        return [
            {
                "event_id": "GDELT-2026-9812",
                "headline": "Dockworkers Union at Major Northern European Container Terminals Votes for 48-Hour Strike",
                "country_affected": "Germany",
                "risk_category": "Port Strike",
                "sentiment_score": -0.74,
                "goldstein_scale": -7.2,
                "impact_level": "HIGH",
                "source_url": "https://www.reuters.com/business/transport/german-port-union-strike-announcement",
                "published_date": "2026-11-12T14:30:00Z"
            },
            {
                "event_id": "GDELT-2026-9813",
                "headline": "Panama Canal Authority Reduces Daily Transit Slots to 28 Vessels Amid Historic Watershed Deficit",
                "country_affected": "Panama",
                "risk_category": "Canal Disruption",
                "sentiment_score": -0.62,
                "goldstein_scale": -4.8,
                "impact_level": "CRITICAL",
                "source_url": "https://www.bloomberg.com/news/panama-canal-slot-restrictions",
                "published_date": "2026-11-13T08:15:00Z"
            },
            {
                "event_id": "GDELT-2026-9814",
                "headline": "Semiconductor Export Licensing Tightens on Advanced Lithography Components",
                "country_affected": "Taiwan",
                "risk_category": "Customs Embargo",
                "sentiment_score": -0.55,
                "goldstein_scale": -5.1,
                "impact_level": "HIGH",
                "source_url": "https://www.ft.com/content/semiconductor-export-restrictions",
                "published_date": "2026-11-13T16:45:00Z"
            },
            {
                "event_id": "GDELT-2026-9815",
                "headline": "Bunker Fuel Prices Rise 4.2% in Singapore Trading Hub Following Red Sea Corridor Security Surcharges",
                "country_affected": "Singapore",
                "risk_category": "Fuel Price Volatility",
                "sentiment_score": -0.38,
                "goldstein_scale": -2.4,
                "impact_level": "MEDIUM",
                "source_url": "https://www.spglobal.com/commodity-insights/bunker-fuel-index",
                "published_date": "2026-11-13T19:00:00Z"
            }
        ]

signals_service = SignalsService()

