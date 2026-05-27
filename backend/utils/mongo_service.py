from pymongo import MongoClient
from config import Config
import certifi

client = MongoClient(
    Config.MONGO_URI,
    tls=True,
    tlsCAFile=certifi.where(),
    serverSelectionTimeoutMS=30000
)

try:
    client.admin.command(
        "ping"
    )

    print(
        "MongoDB Connected Successfully"
    )

except Exception as e:

    print(
        "Mongo Error:",
        e
    )

db = client[
    Config.DB_NAME
]

collection = db[
    Config.COLLECTION_NAME
]