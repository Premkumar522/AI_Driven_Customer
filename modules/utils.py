import json


def save_json(data, path):

    with open(
            path,
            "w") as file:

        json.dump(
            data,
            file,
            indent=4
        )


def load_json(path):

    with open(
            path,
            "r") as file:

        return json.load(file)