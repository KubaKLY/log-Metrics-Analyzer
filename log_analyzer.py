import re
from collections import Counter

# Symulacja logów serwera (IP - Data - Metoda HTTP - Status)
mock_logs = """
192.168.1.1 - [17/Jun/2026] "GET /home HTTP/1.1" 200
192.168.1.5 - [17/Jun/2026] "POST /login HTTP/1.1" 401
192.168.1.1 - [17/Jun/2026] "GET /images/logo.png HTTP/1.1" 200
192.168.1.12 - [17/Jun/2026] "GET /missing-page HTTP/1.1" 404
192.168.1.5 - [17/Jun/2026] "GET /home HTTP/1.1" 200
192.168.1.20 - [17/Jun/2026] "POST /submit HTTP/1.1" 500
"""

def analyze_logs(logs):
    # Wyciąganie kodów statusu HTTP za pomocą Regex
    status_codes = re.findall(r'\" \d{3}', logs)
    status_codes = [code.strip('" ') for code in status_codes]
    
    # Liczenie wystąpień
    stats = Counter(status_codes)
    
    print("=== RAPORT ANALIZY LOGÓW ===")
    for status, count in stats.items():
        print(f"Kod HTTP {status}: {count} wystąpień")
        
    # Prosta heurystyka alertów
    errors = stats.get('500', 0)
    if errors > 0:
        print(f"\n[ALERT] Wykryto błędy serwera (500): {errors}!")

if __name__ == "__main__":
    analyze_logs(mock_logs)
