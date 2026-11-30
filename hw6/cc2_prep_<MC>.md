What I picked: zip_to_coordinates function

What it does: The zip_to_coordinates function takes a string containing the user's inputted zip code and uses the Zipoppotam API to find the what coordinates that zip code is associated with, along with the state and city of the zip code and saves this information to locations.json. However, this process is skipped if the inputted zip code already exists in locations.json. It then returns a dictionary containing this information to be used in the get_weather_for_zip function. On the flow diagram, it sits after the weather.py box and is labeled by the function name "zip_to_coordinates"

What happens if (errors): 

empty input: 
- app.py will catch the possibility of an empty input from the user before the function is called, so it never will reach zip_to_coordinates. However, if it somehow did reach it, nothing in locations.json would match and the Zipoppotam API request would fail and throw a 404 "not found" error.

API fails:
- if Zipoppotam doesn't know the zip code and returns a 404 code, the function will raise a ValueError and will stop the function and tell app.py to send the user a message saying "Something went wrong with the API, or that is not a real zip code. Please try again!"
- other bad responses are caught by raise_for_status and the user recieves the same message of "Something went wrong with the API, or that is not a real zip code. Please try again!"
- if there's a timeout or a internet error, an error will be raised too and the user will see "Something went wrong with the API, or that is not a real zip code. Please try again!"

JSON doesn't exist:
- load_locations() will catch whether or not the JSON exists looking for a FileNotFoundError, and if it's caught, it will return []. This makes it so that Zipoppotam will be called since there's nothing to loop over, and then the location found will be saved using save_location() and "w" which creates the json file if it doesn't already exist

One small change:
- One small change that I could make is that when something from the json that already exists is printed, we still print "Using saved location," but add the zip code as a part of it so that the user has more clarity of what they inputted and more knowledge of what is being used.

Commit link: https://github.com/edwrdss/HCDE310FinalProject/commit/286064300ec6137a6c1e21f80582aeaa38d98aa7#diff-0ea5f5b08678288d6593e1d3d9912c3fee218284643684aaba7c34627ac6d0f6

HW5-

One problem: One problem that the AI found in its review is that the form in home.html used POST, meaning that the user's term never appeared in the URL. This made it so that the test_no_results_message test failed when I didn't search the message by hang since it expected home.html to use GET and have the term be in the URL.

Project issue similarity: Our project doesn't really have the same problem. I checked by searching a zip and making sure that the zipcode showed up in the URL, meaning that GET was used. However, our home.html still accepts both GET and POST, and we can fix this by removing POST completely.
