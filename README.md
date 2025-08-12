# Spotify-Time-Machine
A python script that creates a Spotify playlist for a selected week

To use this script, go to Spotify for developers and create an app in your dashboard, link: https://developer.spotify.com/
Add the app name, description and a valid url to the Redirect URL's field (I used https://www.example.com/), and check the Web API checkbox
After creating the app, copy your client id and secret into the script (Or create environment variables)

When you run the script for the first time, you should be redirected to Spotify's website to confirm that the script can manage your account (in order to create the playlist) and you will be redirected again. Copy that link and paste it into the Python console to create your token in a seperate file that should show up.

Spotipy documentation: https://spotipy.readthedocs.io/en/2.13.0/#
