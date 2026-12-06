# food keywords for each temperature band (these come from temperature_band() in weather.py)
TEMP_KEYWORDS = {
    "freezing": ["soup", "stew", "warming", "casserole", "cheesy", "noodles", "rich", "decadent", "comforting", "creamy", "mashed potatoes", "hot pot", "chowder"],
    "cold": ["comfort food", "stew", "soup", "pasta bake", "curry", "baked", "hearty", "rich", "warm", "comforting", "vegetables", "ramen", "cheesy", "bake", "casserole", "roasted", "slow-cooked", "savory", "spicy", "lasagna", "pot roast", "chili"],
    "mild": ["pasta", "sandwich", "stir fry", "salad", "grilled", "roasted", "burger", "pizza", "hearty", "earthy", "wraps", "falafel", "quesadilla", "wraps"],
    "warm": ["salad", "grilled", "tacos", "refreshing", "tangy", "seared", "savory", "charred", "fresh", "salsa", "avocado", "lemon", "poke bowl"],
    "hot": ["refreshing", "noodles", "salad", "summery", "summer", "zesty", "bright", "fresh", "chilled", "cold noodles", "cucumber", "sushi", "no-cook", "spring rolls"],
}

# food keywords for each condition (these are the words in WMO_CODES in weather.py)
CONDITION_KEYWORDS = {
    "clear": ["barbecue", "grilled", "picnic"],
    "mostly clear": ["wraps", "rice bowl", "Mediterranean"],
    "partly cloudy": ["pasta", "skillet", "flatbread"],
    "overcast": ["comfort", "creamy", "lasagna", "baked"],
    "foggy": ["stew", "soup", "porridge", "warming", "congee", "chowder"],
    "drizzly": ["soup", "ramen", "noodles", "miso", "pho", "broth"],
    "rainy": ["soup", "stew", "ramen", "comfort", "easy", "curry", "dumplings", "one-pot"],
    "heavy rain": ["stew", "chili", "pot pie", "baked", "braised", "slow-cooked"],
    "freezing drizzle": ["soup", "casserole", "easy", "chowder", "creamy", "baked potatoes"],
    "freezing rain": ["stew", "casserole", "hot pot", "pot roast", "dumplings"],
    "snowy": ["stew", "baked", "hearty", "cheesy", "comforting", "risotto", "shepherd's pie", "mashed potatoes"],
    "heavy snow": ["chili", "stew", "casserole", "noodles", "hearty", "homecooked", "braised", "pot roast", "chowder"],
    "stormy": ["comfort food", "mac and cheese", "pot pie", "soup", "hearty", "warm", "fragrant", "creamy", "homemade", "slow-cooked"],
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
