
import json
import os
from datetime import datetime


def save_history(results):
    history_file = "history.json"

    if os.path.exists(history_file):
        try:
            with open(history_file, "r") as file:
                history = json.load(file)

        except (json.JSONDecodeError, OSError):
            history = []
    else:
        history = []

    new_entry = {
        "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "results": results
    }

    history.append(new_entry)

    history = history[-50:]

    with open(history_file, "w") as file:
        json.dump(history, file, indent=4)

    print("\nHistory saved successfully!")
