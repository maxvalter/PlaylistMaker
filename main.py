
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import json
import os
from dotenv import load_dotenv

load_dotenv()

client_id = os.getenv('SPOTIPY_CLIENT_ID')
client_secret = os.getenv('SPOTIPY_CLIENT_SECRET')
redirect_uri = os.getenv('SPOTIPY_REDIRECT_URI')
if not client_id or not client_secret or not redirect_uri:
    raise RuntimeError("Please set SPOTIPY_CLIENT_ID, SPOTIPY_CLIENT_SECRET and SPOTIPY_REDIRECT_URI in your environment or .env file")
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=client_id,
    client_secret=client_secret,
    redirect_uri=redirect_uri,
    scope=scope
))

songs_file = 'songs6.json'

# Scope to create and modify playlists
scope = 'playlist-modify-public'
# Load song list from JSON
with open(songs_file, 'r', encoding='utf-8') as f:
    playlist_data = json.load(f)

# Your Spotify username
username = sp.current_user()['id']

# Playlist name and description
playlist_name = songs_file
description = "lengthy, groovy stuff, AI-curated"

# Song list (can add more here)
# Flatten to a single track list
songs = [track for hour in playlist_data for track in hour['tracks']]

# Create the playlist
playlist = sp.user_playlist_create(user=username, name=playlist_name, public=True, description=description)
playlist_id = playlist['id']

# Search and collect track URIs
track_uris = []
for song in songs:
    results = sp.search(q=song, type='track', limit=1)
    tracks = results.get('tracks', {}).get('items')
    if tracks:
        uri = tracks[0]['uri']
        track_uris.append(uri)
    else:
        print(f"Track not found: {song}")

# Add tracks in batches of 100
for i in range(0, len(track_uris), 100):
    sp.playlist_add_items(playlist_id, track_uris[i:i + 100])

print(f"Playlist created: {playlist['external_urls']['spotify']}")
