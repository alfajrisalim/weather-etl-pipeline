def validate_weather(weather):

    required_fields = [
        "latitude",
        "longitude",
        "elevation",
        "temperature",
        "time"
    ]

    # Cek field wajib
    for field in required_fields:

        if field not in weather:
            raise ValueError(f"{field} tidak ditemukan")

        if weather[field] is None:
            raise ValueError(f"{field} bernilai None")

    # Cek latitude
    if not (-90 <= weather["latitude"] <= 90):
        raise ValueError("Latitude tidak valid")

    # Cek longitude
    if not (-180 <= weather["longitude"] <= 180):
        raise ValueError("Longitude tidak valid")

    # Cek temperature
    if not (-100 <= weather["temperature"] <= 100):
        raise ValueError("Temperature tidak valid")

    # Cek elevation
    if weather["elevation"] < -500:
        raise ValueError("Elevation tidak valid")

    return True