# Context for Copilot

## Who we are
We're a pair of design students in HCDE 310, learning Python and Flask.

## How we work with AI (Stage 4: spec first)
- Don't write specs or checks for us. Before writing code, ask us for what it should do, its inputs and outputs, and 2 or 3 checks, then wait for our answer. After we write them, you may point out what's missing.
- Build in small pieces. Before you change files, tell us which ones. Don't commit.

## How we like to work
Give us the code all at once, but explain each part of the code in a way that isn't super technical. Someone should be able to explain what the function/code does without having a ton of coding knowledge.

## Our project
BiteCast is a website for someone who lives in the USA and wants to find a meal that fits the type or mood of the weather they are experiencing, whether it be extremely cold, hot, rainy, or sunny. The user types in their ZIP code and gets their current weather, a map of where they are, and up to 6 recipes that fit the weather. If they don't like the recipes, they can hit "Shuffle recipes" to get new ones.

Our APIs are Zippopotam.us, Open-Meteo, and RecipeAPI. We aren't using Gemini anymore. We made the weather-to-food matches ourselves with keyword lists (like rainy = soup, stew, comforting).

We save our existing location data from previously inputted zip codes in locations.json. app.py hold the pages and steps, weather.py transforms the zipcode into coordinates and then into weather. recommendations.py holds our list of keywords by temperature and conditions, and recipes.py finds recieps from the RecipeAPI based on the weather, and shuffles results if needed. test_app.py holds our pytests

if the zip code is empty, isn't 5 digits, or doesn't exist, or if the weather service is down, the user sees a message instead of a crash. If recipes fail, we still show the weather plus a message.

RecipeAPI requires a key and has a limit of 500 requests per month. Open-Meteo can't exceed 10000 calls per day.

## Not decided yet
Nothing!

## Wrap up
When we say "wrap up": add an entry to ai_use.md with the date and the files and functions you wrote or changed, one line each, starting with "AI draft: check me." Leave "Reflection:" blank. Suggest a commit message. Don't commit until we say yes.
