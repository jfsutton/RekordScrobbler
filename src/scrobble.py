import pylast
import json
import os
import sys
import time
from datetime import datetime
from dotenv import load_dotenv
# Load env
load_dotenv()
script_dir = os.path.dirname(__file__)


# Global 
api_key = os.getenv('API_KEY')
api_secret = os.getenv('API_SECRET')
username = os.getenv('LASTFM_USERNAME')
password = os.getenv('LASTFM_PASSWORD')

# Login
try:
    network = pylast.LastFMNetwork(
        api_key=api_key,
        api_secret=api_secret,
        username=username,
        password_hash=pylast.md5(password)
    )
except pylast.NetworkError as e:
    print("internet connection error")
    sys.exit()
except pylast.WSError as e:
    print("invalid credentials")
    sys.exit()

# Scrobble list
def scrobble_all(file_path):
    file_path = os.path.join(script_dir, file_path)
    with open(file_path, 'r', encoding="utf-8") as json_file:
        data = json.load(json_file)
    scrobble_batch = []

    for scrobble in data.get("Scrobbles", []):
        artist = scrobble.get("ARTIST", "").strip()
        track = scrobble.get("TRACK", "").strip()
        album = scrobble.get("ALBUM", "").strip()
        timestr = scrobble.get("TIME", "").strip()

        # Skip if artist or track missing
        if not artist or not track:
            print(f"Skipping invalid scrobble (missing artist/track): {scrobble}")
            continue

        # Convert "YYYY-MM-DD HH:MM" to Unix
        try:
            dt = datetime.strptime(timestr, "%Y-%m-%d %H:%M")
            timestamp = int(time.mktime(dt.timetuple()))
        except Exception as e:
            print(f"Skipping invalid time {timestr}: {e}")
            continue

        # Skip future timestamps
        now_ts = int(time.time())
        if timestamp > now_ts:
            print(f"Skipping future scrobble {track} by {artist} at {timestr}")
            continue

        scrobble_batch.append({
            "artist": artist,
            "title": track,
            "album": album,
            "timestamp": timestamp
        })

    # Send in chunks, pylast already does this but doesnt have a buffer
    chunk_size = 50
    for i in range(0, len(scrobble_batch), chunk_size):
        chunk = scrobble_batch[i:i + chunk_size]
        try:
            network.scrobble_many(chunk)
            print(f"Scrobbled {len(chunk)} tracks [{i+1}–{i+len(chunk)} of {len(scrobble_batch)}]")
            time.sleep(1)  # brief pause between batches
        except Exception as e:
            print(f"Error scrobbling batch {i//chunk_size + 1}: {e}")

if __name__ == "__main__":
    scrobble_all()