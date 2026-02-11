import requests
from typing import Dict, Optional, List
from config import Config
import os
import json

class WeatherClient:
    def __init__(self):
        self.config = Config()
        self.session = requests.Session()
    
    def get_current_weather(self) -> Optional[Dict]:
        """Ежедневная агрегация"""
        url = f"{self.config.BASE_URL}/onecall/day_summary"
        params = {
            "lat": 39.099724,
            "lon": -94.578331,
            "date": Config.DATE,
            "appid": self.config.API_KEY,
            "units": "metric", #Необязательный параметр
            "lang": "ru" #Необязательный параметр
        }
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Ошибка запроса: {e}")
            return None
    
    def save_to_history(self, data: Dict, filename: str = "data/weather_history.json"):
        """Сохранить данные в историю"""
        history = []
        try:
            with open(filename, "r", encoding="utf-8") as f:
                history = json.load(f)
        except FileNotFoundError:
            history = []
        
        history.append({
            "lan": data["lan"],
            "lon": data["lon"],
            "tz": data["tz"],
            "date": data["date"],
            "temperature":data["evening"]
        })
        
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=2, ensure_ascii=False)