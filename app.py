import requests
import time
import threading
import os

#Konfiguracja progów ostrzegawczych
CITIES = ["Warsaw", "Zakopane", "Dubai"] 
FREEZING_THRESHOLD = 0
HEAT_THRESHOLD = 30
WIND_THRESHOLD = 20 

os.environ['TERM'] = 'xterm-256color'

def save_to_log(message):
    """Zapisuje alerty do pliku wewnątrz kontenera"""
    with open("alerty_systemowe.txt", "a", encoding="utf-8") as f:
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        f.write(f"[{timestamp}] {message}\n")

def monitor_city(city):
    while True:
        try:
            #Pobieramy dane
            r_data = requests.get(f"http://wttr.in/{city}?format=%t|%w")
            data = r_data.text.replace('°C', '').replace('km/h', '').strip()
            temp_str, wind_str = data.split('|')
            
            temp = int(temp_str)
            wind = int(''.join(filter(str.isdigit, wind_str))) 

            #Pobieramy grafikę ASCII
            r_art = requests.get(f"http://wttr.in/{city}?0&m")
            
            print(f"\033[1;36m[WĄTEK: {threading.current_thread().name}] Lokalizacja: {city}\033[0m")
            
            #Alerty
            #1. MROZ
            if temp <= FREEZING_THRESHOLD:
                msg = f"[ALERT MROZOWY] {city}: {temp}°C! Ryzyko oblodzenia."
                print(f"\033[1;34m{msg}\033[0m") # Niebieski
                save_to_log(msg)
            
            #2. UPAŁ
            if temp >= HEAT_THRESHOLD:
                msg = f"[ALERT UPAŁU] {city}: {temp}°C! Zagrożenie przegrzaniem."
                print(f"\033[1;31m{msg}\033[0m") # Czerwony
                save_to_log(msg)

            #3. WIATR
            if wind >= WIND_THRESHOLD:
                msg = f"[ALERT WIATRU] {city}: {wind} km/h! Niebezpieczne warunki."
                print(f"\033[1;33m{msg}\033[0m") # Żółty
                save_to_log(msg)

            print(r_art.text)
            print("-" * 60)
            
        except Exception as e:
            print(f"Błąd w wątku {city}: {e}")
        
        time.sleep(25)

print("\033[1;32mURUCHAMIANIE SYSTEMU POGODOWEGO... \033[0m")

for c in CITIES:
    t = threading.Thread(target=monitor_city, args=(c,), name=f"Worker-{c}", daemon=True)
    t.start()

while True:
    time.sleep(1)