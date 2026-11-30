## Flow statement
Flow 1 from P2: A user opens the website, submits a zip code, and receives the weather for their zip code.


## Flow diagram: 
![Hand-drawn flow diagram showing how a user's ZIP code is converted into coordinates, saved as location data into a JSON file, and corresponding weather data is retrieved and shown to the user.](Hw6flow.jpg)

## Demo recording: [HW6Demo.mov](HW6Demo.mov)
Screen recording showing a demo of the homepage, a user typing in a zip code and receiving weather data based on their location. Fail cases are shown for if a user enters an invalid ZIP or no ZIP.

## What's left for P3: 

| Priority | The task |
|---------|----------|
| 1 | Figure out recipe-weather matches- we will create the matches ourselves |
| 2 | Connect to RecipeAPI so user will recieve their four recommended recipes | 
| 3 | Test with our 3 people from the audience | 
| 4 | Work on HTML so our app visually looks better & cleaner | 

What's left for P3:

| Priority | The task |
|----------|----------|
| 1 | Create our own weather-to-recipe matches by filling in the keyword lists in reccomendations.py |
| 2 | Connect to RecipeAPI so users receive their four recommended recipes |
| 3 | Show an error message when no recipes are found or RecipeAPI fails |
| 4 | Show recipe details (ingredients and instructions) on results.html |
| 5 | Write 4+ checks, with 2+ as pytest tests in test_app.py (at least 1 for a failure, like an invalid ZIP or the API being down) |
| 6 | Test with our 3 people from the audience,change based on what we see, and have someone try it again (testing.md) |
| 7 | Run check: have someone outside our team run the app from our README on their own computer, and fix where they get stuck |
| 8 | Write the README: who it's for, what they get, design and technical choices, how to run it, hand written vs AI, limitations and next steps |
| 9 | Update .github/copilot-instructions.md to match what we built and write P3/ai_use.md |
| 10 | Fill in our demo slides and record demo video |
| 11 | Work on HTML/CSS so our app looks better and cleaner |
| 12 | Elaborate on depth item (made-for-place), emphasize personalization based on location |



## Design decision since P2
We had some inconsistency in P2 with how the recipe-to-weather matches were going to work- in one place we had said we would be the ones to make those matches but in another place we said that Gemini would make those decisions. But, we've decided that it would be better if we made those matches so we will not rely on Gemini for that portion of our app. The way that we will make those changes is by mapping a list of food keywords to types of weather (e.g. rainy --> soup, comforting, stew, etc). Since we are no longer using Gemini to map these words for us, we will not be including it as one of our APIs.

An additional change that we have made:

P2 listed had only zip_code, latitude, and longitude as keys, but we now are saving zip, city, state, latitude, and longitude instead. We added city and state so users can be informed where the weather is based on the zip code they entered without calling the Zippopotam API again.

In P2, we planned to save the zip code so users wouldn't have to retype it. However, our feedback pointed out that since everyone shares one file, the next person would see the last person's ZIP. Now the app uses the file as a lookup list instead, checking if a ZIP code is already saved before calling Zippopotam. If it is saved, the app uses those coordinates and skips the API call, and if it isn't, the app calls Zippopotam and saves the new location to the file. Since users never see the file, no one can see anyone else's searches, and searching the same ZIP code again is faster.

## Test plan for P3: 
1. College student who likes to cook but usually cooks the same meals each week (Will reach verbally in person through personal connection, test by Dec 4)
2. College student who doesn’t really like to cook much because of time (Will reach verbally in person through personal connection, test by Dec 4) 
3. College student who likes to try new recipes as long as they aren’t too lengthy/difficult (Will reach verbally in person through personal connection, test by Dec 4) 

