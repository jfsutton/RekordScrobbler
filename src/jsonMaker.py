import os
import glob
import json
import csv
import sys
import re
from datetime import datetime, timedelta

def parse_history_file(filepath):
    scrobbles = []
    filename = os.path.basename(filepath)
    # Extract date from filename: HISTORY YYYY-MM-DD
    base_date = filename.replace("HISTORY ", "")
    base_date = re.sub(r" *(\([1-9]\))*.txt", "", base_date)
    # Start counting from 12:00
    current_time = datetime.strptime(f"{base_date} 12:00", "%Y-%m-%d %H:%M")

    with open(filepath, "r", encoding="utf-16", errors="replace") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            artist = row.get("Artist", "").strip()
            track = row.get("Track Title", "").strip()
            album = row.get("Album", "").strip()
            time_str = row.get("Time", "").strip()

            # Parse the track's time as mm:ss duration
            try:
                minutes, seconds = map(int, time_str.split(":"))
                duration = timedelta(minutes=minutes, seconds=seconds)
            except Exception:
                duration = timedelta()  # fallback if parsing fails

            # Assign the current time for this scrobble
            scrobble_time = current_time.strftime("%Y-%m-%d %H:%M")

            scrobble = {
                "ARTIST": artist,
                "TRACK": track,
                "ALBUM": album,
                "TIME": scrobble_time
            }
            scrobbles.append(scrobble)

            # Advance current time by track duration
            current_time += duration

    return scrobbles


def build_json_from_histories(folder):
    all_scrobbles = []
    for filepath in glob.glob(os.path.join(folder, "HISTORY *.txt")):
        all_scrobbles.extend(parse_history_file(filepath))

    return {"Scrobbles": all_scrobbles}


