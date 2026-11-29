#### We did use AI for this assignment.

#### My AI use followed the stage listed at the top of the assignment: 4

#### Transcripts

    Me: [Gave it the code for weather.py]

    AI: Perfect! Since both of your API calls are inside weather.py, we can make all our changes there. You don't need to change app.py or your HTML files.

    We only need to make four small changes.

    1. Import JSON
    At the very top of weather.py, add import json underneath import requests.

    import requests
    import json

    2. Add the load and save functions
    Right above your zip_to_coordinates() function, add:

    # AI-written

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

    This takes care of the load → change → save requirement.

    3. Check if the location is already saved
    Inside your existing zip_to_coordinates() function, find this line:

    zip_code = str(zip_code).strip()

    Directly underneath it, add:

    # check if the ZIP code is already saved
    locations = load_locations()

    for location in locations:
        if location["zip"] == zip_code:
            print("Using saved location")
            return location

    This loops through your saved locations and checks if any of them match the ZIP code the user entered.

    If it finds a match, it returns the saved dictionary instead of calling Zippopotam.us again.

    4. Save new locations
    At the bottom of your zip_to_coordinates() function, you currently have:

    return {
        "zip": data["post code"],
        "city": place["place name"],
        "state": place["state abbreviation"],
        "latitude": float(place["latitude"]),
        "longitude": float(place["longitude"]),
    }

    Replace that portion with:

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

    The only difference is that instead of immediately returning the dictionary, we're assigning it to a variable called location, saving it, and then returning it.

    What your updated function should look like
    Here is your entire updated zip_to_coordinates() function so you can double-check your indentation and placement.


    def zip_to_coordinates(zip_code: str) -> dict:
        """Convert a US ZIP code to coordinates and place info."""

        # strips whitespace from the ZIP code
        zip_code = str(zip_code).strip()

        # check if the ZIP code is already saved
        locations = load_locations()

        for location in locations:
            if location["zip"] == zip_code:
                print("Using saved location")
                return location

        # ask API for ZIP code info if it isn't saved
        resp = requests.get(ZIP_URL.format(zip_code=zip_code), timeout=10)

        if resp.status_code == 404:
            raise ValueError(f"Unknown ZIP code: {zip_code}")

        resp.raise_for_status()

        data = resp.json()
        place = data["places"][0]

        location = {
            "zip": data["post code"],
            "city": place["place name"],
            "state": place["state abbreviation"],
            "latitude": float(place["latitude"]),
            "longitude": float(place["longitude"]),
        }

        # save the new location before returning it
        save_location(location)

    Everything else in weather.py can stay exactly the same.

    How to check that it works
    Run your website again using python3 app.py from your hw6 folder.

    First search

    Enter a ZIP code you haven't saved before.
    Saved new location

    Your terminal should display this message, and a new locations.json file should appear in your hw6 folder.

    Restart the app

    Press Control + C, then run python3 app.py again.

    Second search

    Enter the exact same ZIP code.
    Using saved location

    Your website should still display the weather, but now it's using the location information saved in your JSON file.

    How this satisfies the assignment
    Professor's requirement

    Your implementation

    Pick a saved noun

    Location

    Save to JSON

    locations.json

    Use json.dump()

    save_location()

    Use json.load()

    load_locations()

    Load → change → save

    Load list, append location, save list

    Start empty if file doesn't exist

    except FileNotFoundError

    Data persists after restarting

    Reuse saved coordinates

    Saved data is used by app

    Coordinates are passed to Open-Meteo

    You don't need to create a second user flow because saving and reading locations is now part of your main flow.

    I haven't run your app, so you'll still need to perform the restart test. I've also assumed the five location keys in your existing function match the ones in your P2 data model. Double-check those before submitting, and remember to label the new code as AI-written and log the changes as required by your course.

    Me: Ok I need help with this: Keep your partner able to run it. Keep requirements.txt (pip freeze > requirements.txt) and .env.example (key names, no values) up to date, so your partner can run the app too. For example: requirements.txt (made by pip freeze):

    AI: This is pretty easy! You're basically making sure your partner can download your project and run it on their computer without having to figure out which Python packages or API keys they need. You need two files: requirements.txt and .env.example.

    1. Update requirements.txt 

    This file lists the Python packages installed in your environment, including Flask and requests.

    First, stop your running app using Control + C.

    Make sure your terminal is inside hw6 and your virtual environment is activated (you should see (.venv)).

    Then run:

    pip freeze > requirements.txt

    That's it! This automatically creates or updates requirements.txt in your current folder.

    Open the file in VS Code. You should see something similar to:

    Flask==3.1.0
    requests==2.32.3
    Jinja2==3.1.6
    Werkzeug==3.1.3

    Your version numbers may be different, and you will probably have more packages listed. Since you're reusing your virtual environment from hcde310, it might also include packages from previous assignments.

    2. Create .env.example
    This file tells your partner which API keys they need without exposing your actual secret keys.

    However, your current two APIs don't require API keys:

    API

    Requires a key?

    Zippopotam.us

    No

    Open-Meteo (free public API)

    No

    Gemini (for later)

    Yes

    RecipeAPI (for later)

    Yes

    Since you're only using the first two right now, create a file called .env.example inside hw6 and put:

    # No API keys are required for the current ZIP-to-weather flow.
    If your project already contains Gemini or RecipeAPI code that requires keys, include their environment variable names with empty values instead. Never include your actual API keys.

    3. Check your folder
    Your folder should now look something like this:

    hw6/

    app.py
    weather.py
    locations.json
    templates/

    requirements.txt

    Updated

    .env.example

    New

    progress.md

    4. How does this help your partner?
    When your partner downloads or pulls your project from GitHub, they can activate their own virtual environment and run:

    pip install -r requirements.txt

    This installs the packages listed in your file, so they don't have to install everything individually.

    Then they can run:

    python3 app.py

    5. Push the files to GitHub
    Once you've checked both files, run:

    git add requirements.txt .env.example
    git commit -m "Update project dependencies and environment example"
    git push

    For now, all you really need to do is run pip freeze > requirements.txt and create .env.example. I'd also have your partner confirm they can run the app after pulling your changes, just to verify that everything works on their computer too.

    Me: Does it say i need the new files in templates or no

    AI: No! The instructions don't say to put them inside templates.

    Both requirements.txt and .env.example should go directly inside your hw6 folder, at the same level as app.py.

    Your folder structure should look like this:

    hw6/

    app.py
    weather.py
    locations.json
    requirements.txt

    Step 5
    .env.example

    Step 5
    progress.md

    templates/

    home.html

    results.html

    The HTML filenames above are examples, but the placement is what matters.

    The templates folder is specifically for the HTML files that Flask renders.

    Since your terminal is already inside hw6, running:

    pip freeze > requirements.txt will automatically create the file in the correct spot.


#### Describe or comment next to what the AI wrote. 
All our code is AI written which we have marked. 

#### Reflection



