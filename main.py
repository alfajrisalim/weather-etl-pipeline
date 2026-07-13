from extract import extract_weather
from load import load_weather

cities = [
     ("Jakarta", -6.2, 106.8),
    ("Bandung", -6.9, 107.6),
    ("Surabaya", -7.2, 112.7)
]


    
for kota, lat, lon in cities:
    try:
        print(f"Mengambil data dari {kota}")
        weather = extract_weather(lat, lon)
        load_weather(weather)
        print(f"{kota} Berhasil disimpan...\n")
    except Exception as e:
        print(f"{kota} Gagal disimpan..\n")
        print(e)
