import json

def load_config():
    with open("config.json", "r") as file:
        config = json.load(file)

    return config


if __name__ == "__main__":
    settings = load_config()

    print("Configuration Loaded Successfully!")
    print(settings)
