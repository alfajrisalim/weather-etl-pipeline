import logging
from extract.weather_api import extract_weather
from load.postgres import load_weather
from logs.logger import setup_logging

setup_logging()

cities = [
     ("Jakarta", -6.2, 106.8),
    ("Bandung", -6.9, 107.6),
    ("Surabaya", -7.2, 112.7)
]


    
for kota, lat, lon in cities:
    try:
        logging.info(f"Mengambil data dari {kota}")
        weather = extract_weather(lat, lon)
        load_weather(weather)
        logging.info(f"{kota} Berhasil disimpan...\n")
    except Exception as e:
        logging.info(f"{kota} Gagal disimpan..\n")
        logging.info(e)
