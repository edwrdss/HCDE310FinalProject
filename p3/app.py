from flask import Flask, render_template, request
from dotenv import load_dotenv
import requests

load_dotenv()

import weather
import recipes
import recommendations

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/results", methods=["GET"])
def results():
    # 1: read zip code
    zip_code = (request.values.get("q") or "").strip()

    if zip_code is None or zip_code.strip() == "": # no zip entered
        return render_template("home.html", message="Please enter a ZIP code.")
    if (len(zip_code) != 5 or not zip_code.isdigit()): # Checks if ZIP code is wrong length/has something other than digits
        return render_template("home.html", message="Invalid ZIP code entered.")
    
    # 2: zip --> weather
    try:
        weather_data = weather.get_weather_for_zip(zip_code)
    except ValueError:  # weather.py raises this when api doesn't know the zip
        return render_template("home.html", message=f"We couldn't find the ZIP code {zip_code}. Please check it and try again.")
    except requests.RequestException:  # no internet, timeout, or a weather/zip service error
        return render_template("home.html", message="We couldn't reach the weather service. Please try again!")
    except Exception:  # anything unexpected, so the app shows a message instead of crashing
        return render_template("home.html", message="Something went wrong getting the weather. Please try again!")


    # AI-written

     # 3: weather --> keywords (get_keywords uses both the temperature band and the condition)
    keywords = recommendations.get_keywords(weather_data)

    # if no keywords were found, show an error message
    if len(keywords) == 0:
        return render_template("home.html", message="We had an error matching the weather to recipes. Please try again!")
    
    # 4: keywords --> up to 6 recipes
    # "seen" holds the ids of recipes already shown, sent back by the Shuffle button so the user gets new ones
    seen = [
        s.strip() for s in (request.args.get("seen") or "").split(",")
        if s.strip() and len(s.strip()) <= 64   # ignore blanks and anything suspiciously long
    ]
    try:
        found = recipes.find_recipes(keywords, exclude_ids=seen)  # returns a dict, the list is under "recipes"
    except Exception:
        # still show the weather, just tell the user the recipes didn't load
        return render_template(
            "results.html",
            zip_code=zip_code,
            weather=weather_data,
            recipes=[],
            message="Something went wrong getting recipes. Please try again!",
        )
    recipe_list = found["recipes"]

    # 5: show the results page (message stays None unless nothing matched)
    message = None
    if not recipe_list:
        message = "We couldn't find recipes for this weather. Try a different ZIP code!"

    # remember what the user has seen so far (newest last), keeping only the most recent 30 so the link stays short
    seen_ids = (seen + [str(r["id"]) for r in recipe_list])[-30:]

    return render_template(
        "results.html",
        zip_code=zip_code,
        weather=weather_data,
        recipes=recipe_list,
        message=message,
        seen_ids=",".join(seen_ids),  # the Shuffle button sends this back as "seen"
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)