import requests
import json

ZIP_URL = "https://api.zippopotam.us/us/{zip_code}"
OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"

# AI-written (from P2)

# these codes map to weather conditions, turning numerical codes into descriptive weather terms
WMO_CODES = {
    0: "clear", 1: "mostly clear", 2: "partly cloudy", 3: "overcast",
    45: "foggy", 48: "foggy",
    51: "drizzly", 53: "drizzly", 55: "drizzly",
    56: "freezing drizzle", 57: "freezing drizzle",
    61: "rainy", 63: "rainy", 65: "heavy rain",
    66: "freezing rain", 67: "freezing rain",
    71: "snowy", 73: "snowy", 75: "heavy snow", 77: "snowy",
    80: "rainy", 81: "rainy", 82: "heavy rain",
    85: "snowy", 86: "heavy snow",
    95: "stormy", 96: "stormy", 99: "stormy",
}

# AI-written (from P2) -----

# Load --> change --> save requirement (saves location so it doesn't have to go to Zippopotam everytime)
# reads previously saved locations from the JSON file
def load_locations():
    try:
        with open("locations.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


# adds a new location to the JSON file
def save_location(location):
    locations = load_locations()
    locations.append(location)

    with open("locations.json", "w") as file:
        json.dump(locations, file, indent=4)

# this function converts zipcodes in the US to coordinates, and returns a dictionary with city, state, latitude, and longitude
def zip_to_coordinates(zip_code: str) -> dict:
    """Convert a US ZIP code to coordinates and place info.

    Returns: {"zip", "city", "state", "latitude", "longitude"}
    Raises:  ValueError for malformed or unknown ZIP codes.
    """
    # strips whitespace from the ZIP code
    zip_code = str(zip_code).strip()

    # check if the ZIP code is already saved
    locations = load_locations()

    for location in locations:
        if location["zip"] == zip_code:
            print("Using saved location")
            return location

    resp = requests.get(ZIP_URL.format(zip_code=zip_code), timeout=10) # ask api for zip code info, 10 sec timeout
    if resp.status_code == 404: # if zip code isnt found, raise rror
        raise ValueError(f"Unknown ZIP code: {zip_code}") # send error message back to app.py
    resp.raise_for_status() # if not 200, raise error

    data = resp.json()
    place = data["places"][0] # get first place from list from api response
    location = {
        "zip": data["post code"],
        "city": place["place name"],
        "state": place["state abbreviation"],
        "latitude": float(place["latitude"]),
        "longitude": float(place["longitude"]),
    }
    save_location(location)
    print("Saved new location")
    return location

# -----

# AI-written (from P2)

# turns a temperature number into a word like "cold" or "hot"
def temperature_band(temp_f):
    if temp_f is None:
        return None
    if temp_f <= 32:
        return "freezing"
    if temp_f <= 50:
        return "cold"
    if temp_f <= 68:
        return "mild"
    if temp_f <= 85:
        return "warm"
    return "hot"


# AI-written (from P2)

# asks Open-Meteo for the current weather at a latitude/longitude and returns a dictionary of weather info
def get_current_weather(latitude: float, longitude: float) -> dict:
    # set parameters/filters for open-meteo api request
    params = {
        "latitude": latitude,
        "longitude": longitude,
        # what details we want from the api
        "current": ",".join([
            "temperature_2m", "apparent_temperature", "relative_humidity_2m",
            "precipitation", "weather_code", "cloud_cover", "wind_speed_10m", "is_day",
        ]),
        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
        "precipitation_unit": "inch",
        "timezone": "auto",
    }
    resp = requests.get(OPEN_METEO_URL, params=params, timeout=10)
    resp.raise_for_status()
    cur = resp.json().get("current") or {}

    code = cur.get("weather_code")
    condition = WMO_CODES.get(code) if code is not None else None # match weather code to condition
    temp = cur.get("temperature_2m")
    feels = cur.get("apparent_temperature")
    band = temperature_band(feels if feels is not None else temp) # get temperature band based on feels like or actual temperature

    parts = [p for p in (band, condition) if p] # keeps only words that are not marked None
    is_day = cur.get("is_day") 

    return { # return weather info in dict
        "temperature_f": temp,
        "feels_like_f": feels,
        "humidity_pct": cur.get("relative_humidity_2m"),
        "precipitation_in": cur.get("precipitation"),
        "cloud_cover_pct": cur.get("cloud_cover"),
        "wind_mph": cur.get("wind_speed_10m"),
        "is_day": bool(is_day) if is_day is not None else None,
        "weather_code": code,
        "condition": condition,
        "temp_band": band,
        "summary": " and ".join(parts) if parts else "unknown weather",
        "ui_label": f"{condition} day" if condition else "day",
    }


# AI-written

# the one function app.py calls: ZIP code in -> weather info (plus city and state) out
def get_weather_for_zip(zip_code): 
    place = zip_to_coordinates(zip_code) # returns location
    weather = get_current_weather(place["latitude"], place["longitude"]) # reutrns dict of current weather 
    weather["city"] = place["city"]
    weather["state"] = place["state"]

    weather["latitude"] = place["latitude"]
    weather["longitude"] = place["longitude"]
    
    return weather # send to app.py where fuction is called