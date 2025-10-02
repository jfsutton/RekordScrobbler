# Rekordscrobbler: Rekordbox history scrobbler
This takes a small amount of code from https://github.com/marrrkkk/lastfm-auto-scrobbler, credit where credit is due

## What it does
This allows you to automatically scrobble a folder of Rekordbox histories.

## Usage/Installation
1. Clone the repo
2. Ensure you have a Last.Fm api key (very easy to make: https://www.last.fm/api/account/create)
3. Change the values in .env to your credentials/api key
4. Create a folder with the rekordbox histories you wish to scrobble, all exported as .txt (dont alter the file names)
5. in src, run "python main.py (path to your history folder)"

Note: all scrobbles start at Noon from whatever day is listed on the history file.
Each scrobble after the first is 12:00 + track length of previous scrobbles