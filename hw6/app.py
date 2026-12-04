from flask import Flask, render_template, request
from dotenv import load_dotenv
load_dotenv()

import weather
# import recipes
# import reccomendations

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/results", methods=["GET", "POST"])
def results():
    # 1: read zip code
    zip_code = (request.values.get("q") or "").strip()

    if zip_code is None or zip_code.strip() == "": # no value was received at all or string was received but there wasn't anything
        return render_template("home.html", message="Please enter a ZIP code.")
    if (len(zip_code) != 5 or not zip_code.isdigit()): # Checks if ZIP code is wrong length/has something other than digits
        return render_template("home.html", message="Invalid ZIP code entered.")
    
    # 2: zip --> weather
    try:
        weather_data = weather.get_weather_for_zip(zip_code)
    except Exception:
        return render_template("home.html", message="Something went wrong with the API, or that is not a real zip code. Please try again!")
    return render_template("results.html", zip_code=zip_code, weather=weather_data)  # show the weather page

"""
    # AI-written

    # 3: weather --> keywords
    keywords = reccomendations.get_keywords(weather_data)

    # 4: keywords --> 4 recipes
    try:
        found = recipes.find_recipes(keywords)  # returns a dict, the list is under "recipes"
    except Exception:
        return render_template(
            "home.html",
            message="Something went wrong with getting recipes. Please try again!",
        )
    recipe_list = found["recipes"]

    # Step 5: show the results page (message stays None unless nothing matched)
    message = None
    if not recipe_list:
        message = "We couldn't find recipes for this weather. Try a different ZIP code!"

    return render_template(
        "results.html",
        zip_code=zip_code,
        weather=weather_data,
        recipes=recipe_list,
        message=message,
    )
"""

if __name__ == "__main__":
    app.run(debug=True)
