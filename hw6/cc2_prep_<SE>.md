What I picked: results() function

What it does: The results() function gets the zip code the user types in, calls the weather function, and shows the results to the user. It first gets the zip code the user types in, checks if it is an invalid zip or if there is an empty zip code entered, then if it passes these two checks it gets the corresponding weather and if successful, it shows it to the user through results.html. On the diagram, it mainly its at the app.py stage. 

What happens if (errors): This function does handle cases if the input is empty or invalid, which are the two if-statement lines. The user will get a message telling them their zip is invalid or to enter a zip code. If the API fails to retrieve the corresponding weather data, they will also get a message that tells them the API didn’t work. If the JSON file doesn’t exist, then [] is returned from load_location in weather.py (because the weather_data line calls get_weather_for_zip --> zip_to_coordinates which uses load_locations to open locations.json). Also, after [] is returned, Zippotum gets the location info and save_location() saves it.
One small change: A change I could make is maybe making the error messages more specific to help the user, like the invalid zip code message (line 24).

Commit link: https://github.com/edwrdss/HCDE310FinalProject/commit/286064300ec6137a6c1e21f80582aeaa38d98aa7#diff-894f72678f5f0f950a0652de3cd7668fb246342214de9d22ab4e2a3e518503e2

HW5- 

One problem: One problem that the AI review found was the lack of specific handling of errors which made it so requests.get() could fail from different cases, like the internet losing connection or if the API didn’t work. It was fixed by adding in try/except code that uses requests.RequestException and catches the error inside api.py first which returns None, and then app.py checks for it. I tested it by turning off my wifi to create an error and see what was displayed, which I could also try in a different scenario. 

Project issue similarity: Our project doesn’t have the same exact problem, but it does have a similar problem with being less specific with handling errors. It would be in app.py where we also have try/except code that uses except Exception, not except requests.RequestException. 
