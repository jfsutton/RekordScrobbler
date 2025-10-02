from scrobble import scrobble_all
from jsonMaker import build_json_from_histories
import os
import sys
import json

def main():
    input_folder =  sys.argv[1]
    output_file = "scrobbles.json"

    try:
        os.remove(output_file)
        print(f"Old '{output_file}' deleted")
    except Exception as e:
        print(":)")

    data = build_json_from_histories(input_folder)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(f"Saved {len(data['Scrobbles'])} scrobbles to {output_file}")

    scrobble_all(output_file)
        
if __name__ == '__main__':
    main()