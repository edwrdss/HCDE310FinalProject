import os
import time
import requests
import random

RECIPEAPI_URL = "https://recipeapi.io/api/v1/recipes"
RECIPE_COUNT = 6
PER_KEYWORD = 2
FETCH_COUNT = 10

# AI-written

# our own kind of error, for problems the developer needs to fix (missing key, bad key, monthly limit)
# this is different from "no results", which just means we move on to the next keyword
class RecipeAPIError(Exception):
    pass


# reads the error name RecipeAPI sends back when something goes wrong (like "RATE_LIMIT")
def _error_code(resp):
    try:
        return resp.json().get("error", {}).get("code")
    except (ValueError, AttributeError):
        return None


# makes one request to RecipeAPI for one keyword; if we're asking too fast, waits a second and tries once more
def _request(keyword, per_page):
    key = os.environ.get("RECIPEAPI_KEY")  # the key lives in .env, never in the code
    if not key:
        raise RecipeAPIError("RECIPEAPI_KEY is not set. Add it to your .env file.")
    for attempt in range(2):
        resp = requests.get(
            RECIPEAPI_URL,
            params={"search": keyword, "per_page": per_page},  # searches recipe names
            headers={"Authorization": f"Bearer {key}"},
            timeout=10,
        )
        if resp.status_code == 429 and _error_code(resp) == "RATE_LIMIT" and attempt == 0:
            time.sleep(1.1)
            continue
        return resp
    return resp


# turns a number like 2.0 into "2" so ingredients read nicely
def _format_quantity(q):
    if q is None:
        return ""
    if isinstance(q, float) and q.is_integer():
        q = int(q)
    return str(q)


# keeps only the recipe info our pages need, and turns each ingredient into a readable line like "2 clove Garlic"
def _normalize(recipe):
    ingredients = []
    for ing in recipe.get("ingredients") or []:
        if not isinstance(ing, dict) or not ing.get("name"):
            continue
        parts = [_format_quantity(ing.get("quantity")), ing.get("unit") or "", ing["name"]]
        text = " ".join(p for p in parts if p)
        if ing.get("optional"):
            text += " (optional)"
        ingredients.append(text)
    return {
        "id": recipe["id"],
        "title": recipe["name"],
        "description": recipe.get("description"),
        "cuisine": recipe.get("cuisine"),
        "meal_type": recipe.get("meal_type"),
        "difficulty": recipe.get("difficulty"),
        "dietary_tags": recipe.get("dietary_tags") or [],
        "servings": recipe.get("servings"),
        "prep_time": recipe.get("prep_time"),
        "cook_time": recipe.get("cook_time"),
        "calories_per_serving": recipe.get("calories_per_serving"),
        "protein": recipe.get("protein"),
        "instructions": recipe.get("instructions") or [],  # a list of steps
        "ingredients": ingredients,                         # a list of readable lines
    }


# searches RecipeAPI for one keyword and returns a list of recipes
# returns [] if nothing was found or the internet failed, so the caller can try the next keyword
# raises RecipeAPIError if the key is missing/rejected or the monthly limit is used up
def search_recipes(keyword, per_page=RECIPE_COUNT):
    try:
        resp = _request(keyword, per_page)
    except requests.RequestException:
        return []
    if resp.status_code == 401:
        raise RecipeAPIError("RecipeAPI rejected the key. Check RECIPEAPI_KEY in .env.")
    if resp.status_code == 429 and _error_code(resp) == "USAGE_LIMIT_EXCEEDED":
        raise RecipeAPIError("RecipeAPI monthly request limit used up (free plan = 500/month).")
    if resp.status_code != 200:
        return []
    try:
        data = resp.json().get("data")
    except (ValueError, AttributeError):
        return []
    if not isinstance(data, list):
        return []
    return [
        _normalize(r) for r in data
        if isinstance(r, dict) and r.get("id") is not None and r.get("name")
    ]


# the one function app.py calls: keywords in -> up to 4 recipes out
# goes through the keywords in order. RecipeAPI sends results alphabetically, so for each keyword we ask for
# FETCH_COUNT recipes, shuffle them, and take up to PER_KEYWORD, so you get different recipes each search.
# then it tops up from the leftovers and shuffles the final list.
# No fallback: if nothing matches, the list is empty and app.py shows its "couldn't find recipes" message.
def find_recipes(keywords, count=RECIPE_COUNT, per_keyword=PER_KEYWORD, fetch_count=FETCH_COUNT):
    recipes, seen_ids = [], set()   # recipes we're keeping, and their ids (so we never add the same one twice)
    tried, used = [], []            # keywords we searched, and the ones that actually gave us recipes
    leftovers = []                  # extra recipes from keywords we already searched, in case we need them

    # first pass: a few recipes from each keyword, in order
    for kw in keywords:
        if len(recipes) >= count:   # stop once we have enough
            break
        kw = (kw or "").strip().lower()
        if not kw or kw in tried:   # skip blanks and repeats
            continue
        tried.append(kw)

        results = search_recipes(kw, per_page=fetch_count)  # a bigger pool than we need
        random.shuffle(results)                              # mix it up so it isn't alphabetical

        taken = 0
        for r in results:
            if r["id"] in seen_ids:
                continue
            if taken < per_keyword and len(recipes) < count:
                recipes.append(r)
                seen_ids.add(r["id"])
                taken += 1
            else:
                leftovers.append(r)
        if taken:
            used.append(kw)

    # second pass: if we're still short, fill the gaps from the leftovers
    random.shuffle(leftovers)
    for r in leftovers:
        if len(recipes) >= count:
            break
        if r["id"] not in seen_ids:
            recipes.append(r)
            seen_ids.add(r["id"])

    random.shuffle(recipes)  # so the cards aren't grouped by keyword either

    return {"recipes": recipes, "keywords_tried": tried, "keywords_used": used}