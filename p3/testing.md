### 3 tests with people

| Person | What we asked them to do | What we saw | One change we made |
|---|---|---|---| 
| College student who likes to cook but usually cooks the same meals each week | Type in a zip code and wait for recipe results | Site loaded correctly, took a few seconds for user to look through the recipe options. They said the site was a bit bright and hard to read | Change some HTML code to make the site easier to read and more appealing, including color palette, font choices, and information architecture |
| College student who doesn’t really like to cook much because of time | Type in a zip code and wait for recipe results | Site loaded correctly, user enjoyed the different features (map, weather info, recipes) but asked about having different recipe options | Implemented a shuffle recipe feature that generated new recipes for more variety in options| 
| College student who likes to try new recipes as long as they aren’t too lengthy/difficult | Type in a zip code and wait for recipe results | User feedback: the example zip code in the input box is confusing for users and makes it seem like there’s existing output, thinks that recipes are fitting, and wants the emojis to wiggle. Also wants a way to return to recpes they liked in the future| Shuffles through the emojis, changed the placeholder text in the input box to not be a zip code to avoid confusion | 


### Run check
Karen and Bryce tested our repo install and were confused about .venv. We then realized our .venvs were in the parent folder, so we set one up in the HCDE310FinalProject folder and activated it.

### Our tests 
| # | Check | Pass or fail |
|---|---|---|
| 1 | Home page loads successfully | Pass | 
| 2 | Entering a valid zip code will show user the correct, corresponding weather information | Passes in pytest |
| 3 | API test failure: user receives an error message for a correctly formatted but nonexistent ZIP code instead of crashing | Passes in pytest |
| 4 | User enters valid zip code and receives six recipe recommendations  | Passes |