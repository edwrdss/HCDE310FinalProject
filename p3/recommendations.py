# food keywords for each temperature band (these come from temperature_band() in weather.py)
TEMP_KEYWORDS = {
    "freezing": ["soup", "stew", "warming", "casserole", "cheesy", "noodles", "rich", "decadent", "comforting"],
    "cold": ["comfort food", "stew", "soup", "pasta bake", "curry", "baked", "hearty", "rich", "warm", "comforting", "vegetables", "curry", "cheesy", "bake", "casserole", "roasted", "slow-cooked", "savory", "spicy"],
    "mild": ["pasta", "sandwich", "stir fry", "salad", "grilled", "roasted", "burger", "pizza", "hearty", "earthy"],
    "warm": ["salad", "grilled", "tacos", "refreshing", "tangy", "seared", "savory", "charred", "fresh"],
    "hot": ["refreshing", "noodles", "salad", "summery", "summer", "zesty", "bright", "fresh"],
}

# food keywords for each condition (these are the words in WMO_CODES in weather.py)
CONDITION_KEYWORDS = {
    "clear": [],
    "mostly clear": [],
    "partly cloudy": ["pasta"],
    "overcast": ["comfort", "baked"],
    "foggy": ["stew", "soup", "porridge", "warming"],
    "drizzly": ["soup", "ramen", "noodles"],
    "rainy": ["soup", "stew", "ramen", "comfort", "easy"],
    "heavy rain": ["stew", "chili", "pot pie", "baked"],
    "freezing drizzle": ["soup", "casserole", "easy"],
    "freezing rain": ["stew", "casserole"],
    "snowy": ["stew", "baked", "hearty", "cheesy", "comforting"],
    "heavy snow": ["chili", "stew", "casserole", "noodles", "hearty", "homecooked"],
    "stormy": ["comfort food", "mac and cheese", "pot pie", "soup", "hearty", "warm", "fragrant"],
}

# takes the weather dict from weather.py and returns a list of food keywords
def get_keywords(weather: dict) -> list:
    keywords = []

    # condition keywords first, then temperature keywords
    condition_key = CONDITION_KEYWORDS.get(weather.get("condition"), []) # condition from weather.py
    temp_key =  TEMP_KEYWORDS.get(weather.get("temp_band"), []) # what it feels like + categorized in weather.py by temperature_band

    # remove duplicates but keep the order
    for word in condition_key:
        if word not in keywords:
            keywords.append(word)

    for word in temp_key:
        if word not in keywords:
            keywords.append(word)
   

    # return compiled keywords; if empty or missing --> app.py will take care
    return keywords
