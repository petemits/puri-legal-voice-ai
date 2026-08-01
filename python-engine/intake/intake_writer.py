import json
from datetime import datetime

FILE = "data/intake.json"

def save_intake(ctx):
    entry = {
        "time": str(datetime.now()),
        "data": ctx
    }

    try:
        with open(FILE, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(entry)

    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)
