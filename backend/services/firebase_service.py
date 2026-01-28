
import requests
from config import FIREBASE_DB_URL

def log_search(data):
    requests.post(FIREBASE_DB_URL + "/logs.json", json=data)
