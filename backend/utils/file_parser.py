import pandas as pd
import json


def parse_file(filepath):

    if filepath.endswith(".json"):

        with open(filepath, "r", encoding="utf-8") as f:

            data = json.load(f)

    elif filepath.endswith(".csv"):

        df = pd.read_csv(filepath)

        data = df.to_dict(orient="records")

    elif filepath.endswith(".xlsx"):

        df = pd.read_excel(filepath, engine="openpyxl")

        data = df.to_dict(orient="records")

    else:

        raise Exception("Unsupported file type")

    return data