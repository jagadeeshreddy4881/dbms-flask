from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo.errors import PyMongoError

import os

from utils.file_parser import parse_file
from utils.filters import apply_filters
from utils.mongo_service import collection


app = Flask(__name__)

CORS(app)

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


@app.route("/", methods=["GET"])
def home():

    return jsonify(
        {
            "message":
            "Flask Mongo API Running"
        }
    )


@app.route(
    "/bulk-upload",
    methods=["POST"]
)
def bulk_upload():

    try:

        if "file" not in request.files:

            return jsonify(
                {
                    "error":
                    "No file uploaded"
                }
            ), 400

        file = request.files["file"]

        filepath = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        file.save(filepath)

        parsed_data = parse_file(
            filepath
        )

        filtered_data = apply_filters(
            parsed_data
        )

        inserted_count = 0

        if filtered_data:

            result = (
                collection.insert_many(
                    filtered_data
                )
            )

            inserted_count = len(
                result.inserted_ids
            )

        return jsonify(
            {
                "status":
                "success",

                "records_inserted":
                inserted_count
            }
        )

    except PyMongoError as e:

        return jsonify(
            {
                "mongodb_error":
                str(e)
            }
        ), 500

    except Exception as e:

        return jsonify(
            {
                "error":
                str(e)
            }
        ), 500


@app.route(
    "/fetch",
    methods=["GET"]
)
def fetch_data():

    query = {}

    location = request.args.get(
        "location"
    )

    salary = request.args.get(
        "salary"
    )

    if location:

        query[
            "location"
        ] = location

    if salary:

        query[
            "salary"
        ] = {
            "$gte":
            int(salary)
        }

    data = list(

        collection.find(
            query,
            {
                "_id": 0
            }
        )

    )

    return jsonify(data)


@app.route(
    "/aggregate",
    methods=["GET"]
)
def aggregate_data():

    pipeline = [

        {
            "$group": {

                "_id":
                "$location",

                "count": {
                    "$sum": 1
                }

            }
        }

    ]

    result = list(
        collection.aggregate(
            pipeline
        )
    )

    return jsonify(
        result
    )


if __name__ == "__main__":

    app.run(
        debug=True
    )