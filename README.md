## Who it's for
Our project is designed for college students who cook for themselves but struggle to decide what to make. They might find themselves repeatedly cooking the same meals because they are familiar, convenient, and take less time. We wanted to create a way for students to discover new recipes in a personalized way by connecting to their location weather, while reducing the amount of time and effort spent deciding what to eat.

## What they get
Our website recommends recipes based on the current weather conditions of a user's location. A user enters their ZIP code, then users can receive six recipe recommendations that correspond to their local weather.

Although users could look up their weather and browse recipes separately, our website connects these two resources and makes personalized recommendations for them. For example, on a cold and rainy day, a user might receive warm and comforting meal recommendations, while on a hot and sunny day, they may receive lighter and more refreshing suggestions.

## Design choices, and why
Our project is a website, and we chose this because it's easily accessible through a browser and doesn't require users to download an app or make an account to access it.

The website generates recommendations when a user types and submits a zip code. This allows them to receive recommendations based on their current weather conditions whenever they need meal inspiration.

Our project saves previous searched locations, which includes fields like ZIP codes, cities, states, and coordinates, in our locations.json file. This makes the zip-to-location process more efficient by reducing unnecessary API calls if a ZIP code has already been searched. But, we don't save weather information because it is constantly changing.

For error cases, our website checks that a user has entered a five digit ZIP code before making an API request. If an API fails or the ZIP code doesn't exist, our website will show an error message instead of crashing. 

## Technical choices, and why
For outside resources, we used Zippopotam.us to help convert a user's ZIP code into latitude and longitude coordinates, Open-Meteo API that grabs the current weather condition information of the ZIP code's coordinates, and RecipeAPI to get recipes and corresponding recipe information based on generated keywords. We chose these resources because each helps to collect information that we needed to connect weather conditions with meal recommendations. 

Our depth item is "made for a place" because our website is personalized for a user’s location and corresponds to the weather circumstances they are experiencing in the location they search for. We also implement a Leaflet map as a visual artifact to improve visibility of system status by giving users more information.

We use locations.json to store previously searched zip code information. Before requesting coordinates from Zippopotam, the site will check if the ZIP code or location has already been saved on the JSON file. If it hasn't, the corresponding information will be grabbed from Zippopotam and then saved to locations.json. 

## How to run it
1. Clone this repository and open it in VSCode.
2. Open the terminal and create a virtual environment: python3 -m venv .venv
3. Activate the virtual environment: source .venv/bin/activate
4. Install the required dependencies: pip install -r requirements.txt
5. In the terminal type in: cd p3
6. Create an .env file using .env.example as a reference and insert your RecipeAPI key
7. Start the Flask application: python3 app.py
8. Copy and paste http://127.0.0.1:5001/ in your browser.

## What's hand-written vs. AI-generated
Almost all the code in the .py files were AI-written (except recommendations.py where we instead asked AI to guide us through the process of writing it) while the files with answers or responses to questions or explanations as well as the flow diagram were hand-written. More in depth information on our AI usage can be found in our ai_use.md file here: [ai_use.md file](p3/ai_use.md)

## Limitations 
Our website currently only supports US ZIP codes which limits accessibility to any users outside the US. In RecipeAPI, there is a limit to the number of free API requests per month, which limits how many searches our website can support. The keywords and preferences we have created are subjective, which means they might not align exactly with a user's preference. For example, a user will be recommended a soup if their weather is rainy, but they may prefer something light and refreshing instead. 

## Next steps
1. Add an option to save or favorite recipes so that users can return and view recipes that caught their eye, since the recipe results are randomized and dependent on weather conditions. This is based on feedback we received. 

2. Make it so that users can plan for the future forecast and look for recipes dependent on future weather conditions and not just current weather by allowing users to filter by temperature and conditon for recipes

## Demo video 

[Watch our BiteCast demo video here](https://drive.google.com/file/d/1Jq3T4YLgxuYg9NFgWzjl2Ix9O6i3C16q/view?usp=sharing)