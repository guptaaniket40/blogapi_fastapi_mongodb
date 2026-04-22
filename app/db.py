from mongoengine import connect
import os
from dotenv import load_dotenv

load_dotenv()

connect(
    db=os.getenv("MONGO_DB"),
    host=os.getenv("MONGO_HOST"),
    port=int(os.getenv("MONGO_PORT"))
)