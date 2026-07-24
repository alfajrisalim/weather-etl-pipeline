import psycopg2
from config import config 

def load_weather(weather):
    conn = psycopg2.connect(
        host = config.HOST,
        database = config.DATABASE,
        user = config.USER,
        password = config.PASSWORD,
        port = config.PORT
    )

    cur = conn.cursor()
    sql = """
    INSERT INTO weather
    (latitude, longitude, elevation, temperature, time)

    VALUES (%s,%s,%s,%s,%s)

    ON CONFLICT (latitude, longitude, time)
    DO NOTHING
    """
    cur.execute(sql,( 
                weather["latitude"],
                weather["longitude"],
                weather["elevation"],
                weather["temperature"],
                weather["time"]))
    conn.commit()
    cur.close()
    conn.close()
