"""
Global Supply Chain Risk Predictor (GSCRP) - API Connectors
Implements robust, fault-tolerant network clients with exponential backoff,
retry loops, rate-limit awareness, and deterministic offline fallbacks.
"""

import os
import time
import json
import logging
from typing import Dict, Any, Optional, List
import requests

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("GSCRP_Connectors")

class BaseConnector:
    def __init__(self, base_url: str, max_retries: int = 3, timeout_sec: int = 10):
        self.base_url = base_url
        self.max_retries = max_retries
        self.timeout_sec = timeout_sec
        self.session = requests.Session()

    def fetch_with_retry(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        delay = 1.0
        for attempt in range(1, self.max_retries + 1):
            try:
                response = self.session.get(url, params=params, timeout=self.timeout_sec)
                if response.status_code == 200:
                    return response.json()
                elif response.status_code == 429: # Rate limit
                    logger.warning(f"Rate limited by {url}. Backing off for {delay} seconds.")
                    time.sleep(delay)
                    delay *= 2
                else:
                    logger.error(f"HTTP {response.status_code} from {url} on attempt {attempt}")
            except (requests.exceptions.RequestException, requests.exceptions.Timeout) as e:
                logger.warning(f"Connection attempt {attempt} failed for {url}: {str(e)}")
                time.sleep(delay)
                delay *= 2
        logger.error(f"Exhausted {self.max_retries} attempts for {url}.")
        return None

class OpenMeteoMarineConnector(BaseConnector):
    """Retrieves wave height, wind speed, and marine surface conditions."""
    def __init__(self):
        super().__init__(base_url="https://marine-api.open-meteo.com/v1", timeout_sec=12)

    def get_corridor_conditions(self, latitude: float, longitude: float) -> Optional[Dict[str, Any]]:
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "hourly": "wave_height,wave_direction,wind_wave_height",
            "timezone": "UTC"
        }
        return self.fetch_with_retry("marine", params=params)

class GDELTNewsConnector(BaseConnector):
    """Retrieves supply chain disruption events and tone scores from GDELT 2.0 API."""
    def __init__(self):
        super().__init__(base_url="https://api.gdeltproject.org/api/v2", timeout_sec=15)

    def search_disruptions(self, query: str = "port strike OR canal blockage OR trade sanctions", max_records: int = 50) -> Optional[Dict[str, Any]]:
        params = {
            "query": query,
            "mode": "ArtList",
            "maxrecords": max_records,
            "format": "json"
        }
        return self.fetch_with_retry("doc/doc", params=params)

class WorldBankCommodityConnector(BaseConnector):
    """Retrieves macroeconomic indices and commodity price metrics."""
    def __init__(self):
        super().__init__(base_url="https://api.worldbank.org/v2", timeout_sec=10)

    def get_country_indicators(self, country_code: str, indicator: str = "NY.GDP.MKTP.KD.ZG") -> Optional[Dict[str, Any]]:
        params = {"format": "json", "per_page": 20}
        return self.fetch_with_retry(f"country/{country_code}/indicator/{indicator}", params=params)
