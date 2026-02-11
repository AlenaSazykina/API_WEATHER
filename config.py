import os
from typing import Optional

class Config:
    #Можно как вшить в конфиг, так и использовать окружение для хранения API_KEY
    API_KEY: str = os.getenv("OPENWEATHER_API_KEY", "your_api_key_here")
    BASE_URL: str = "https://api.openweathermap.org//data/3.0"
    DATE: str = "2026-02-11"

"""
Получите бесплатный API ключ можно на openweathermap.org.
"""