CREATE TABLE weather (
    id SERIAL PRIMARY KEY,
    latitude FLOAT,
    longitude FLOAT,
    elevation FLOAT,
    temperature FLOAT,
    time TIMESTAMP,

    UNIQUE(latitude, longitude, time)
);