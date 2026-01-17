# Rozproszony System pogodowy 

## 1. Cel projektu
Projekt rozwiązuje problem monitorowania zagrożeń pogodowych w czasie rzeczywistym dla potrzeb logistyki i rolnictwa. System analizuje dane z wielu lokalizacji jednocześnie, identyfikując ryzyka takie jak przymrozki, upały oraz silne porywy wiatru.

## 2. Zastosowane rozwiązania techniczne

### Architektura Mikroserwisowa (Programowanie Rozproszone)
System składa się z trzech niezależnych kontenerów zarządzanych przez **Docker Compose**:
* **Monitor-Pogodowy**: Główna aplikacja analityczna (Python).
* **Glances**: Zaawansowany moduł monitoringu zasobów systemowych i stanu kontenerów.
* **Dozzle**: Interfejs do strumieniowania i wizualizacji logów w czasie rzeczywistym.

### Programowanie Równoległe
Wewnątrz kontenera aplikacji zastosowano **wielowątkowość (Python threading)**. Każda lokalizacja jest monitorowana przez osobny wątek ("worker"), co pozwala na równoległe pobieranie i przetwarzanie danych bez blokowania głównego procesu.

### Mechanizmy Persistence (Trwałość danych)
System implementuje zapis zdarzeń krytycznych do pliku `alerty_systemowe.txt`, co pozwala na późniejszą analizę historyczną incydentów pogodowych.

## 3. Instrukcja uruchomienia

### Wymagania:
* Docker Desktop zainstalowany i uruchomiony.

### Uruchomienie:
1. Otwórz terminal w folderze projektu.
2. Uruchom komendę:
   ```bash
   docker compose up --build
3. Monitoruj alerty (Dozzle): `http://localhost:8888`
4. Monitoring (Glances): `http://localhost:61208`