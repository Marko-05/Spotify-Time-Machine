import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy.oauth2 import SpotifyOAuth

user_input = input("Enter the date you want to travel to (YYYY-MM-DD): ")
year = user_input[:4]

# Copy the User-agent field that shows up on this website: https://www.whatismybrowser.com/detect/what-http-headers-is-my-browser-sending/
header = {"User-agent": "YOUR USER AGENT"}


response = requests.get(f"https://www.billboard.com/charts/hot-100/{user_input}/",headers=header)
response.raise_for_status()


#Scrapes the titles for the top 100 songs of the provided date
soup = BeautifulSoup(response.text,"html.parser")
titles = soup.select("li ul li h3")


title_list = [title.text.strip() for title in titles]
print(title_list)

scope = "playlist-modify-private"

# Insert your client id and secret from your Spotify app as well as your Spotify username
sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope=scope,
        redirect_uri="https://www.example.com/",
        client_id="YOUR CLIENT ID",
        client_secret="YOUR CLIENT SECRET",
        show_dialog=True,
        cache_path="token.txt",
        username="YOUR USERNAME"
    )
)
user_id = sp.current_user()["id"]


list_of_URIs = []
#Gets all of the URI links of the songs, skips any that don't exist
for song in title_list:
    result = sp.search(q=f"track:{song} year:{year}", type="track")
    print(result)
    try:
        uri = result["tracks"]["items"][0]["uri"]
        list_of_URIs.append(uri)
    except IndexError:
        print(f"{song} doesn't exist in Spotify. Skipped.")

print(len(title_list))
print(list_of_URIs)

# Creates the playlist and inserts the songs
# for some reason, the playlist created is public, needs to be manually set to private
playlist = sp.user_playlist_create(user=user_id,name=f"{user_input} Billboard 100",public=False,collaborative=False)
print(playlist)

sp.playlist_add_items(playlist["id"],list_of_URIs,)
