import json
from datetime import datetime

def log_run(data):
    filename = f"logs/run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)