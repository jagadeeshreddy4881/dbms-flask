import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

load_dotenv(
    os.path.join(
        BASE_DIR,
        ".env"
    )
)


class Config:

    MONGO_URI = os.getenv(
        "MONGO_URI"
    )

    DB_NAME = os.getenv(
        "DB_NAME"
    )

    COLLECTION_NAME = os.getenv(
        "COLLECTION_NAME"
    )
print(Config.DB_NAME)
print(Config.COLLECTION_NAME)