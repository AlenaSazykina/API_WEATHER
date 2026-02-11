from datetime import datetime
from weather_client import WeatherClient
from config import Config

def main():
    client = WeatherClient()
    config = Config()
    
    print("🌤️ Проверка погоды")
    print("-" * 30)
    
    # Получение погоды за определенный день
    weather_data = client.get_current_weather()
    
    if weather_data:
        humidity = weather_data["humidity"]["afternoon"]
        
        print(f"\n🌍 {weather_data['lan']}, {weather_data['lon']}")
        print(f"Часовой пояс: {weather_data['tz']}")
        print(f"🌡️ Температура: {weather_data['temperature']['evening']}°C")
        print(f"💧 Влажность: {humidity}%")
        print(f"Дата: {weather_data["date"]}")
        
        # Сохранение в историю
        client.save_to_history(weather_data)
        print("\n✅ Данные сохранены в историю!")
        
    else:
        print("❌ Не удалось получить данные о погоде")

if __name__ == "__main__":
    main()

