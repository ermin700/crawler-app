from flask import Flask, render_template
from pymongo import MongoClient
import os

app = Flask(__name__)

# MongoDB connection
MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017/")
client = MongoClient(MONGO_URI)
db = client["crawlerdb"]
collection = db["links"]  # or 'quotes' if you updated your crawler

@app.route("/")
def index():
    # Fetch all quotes
    quotes = list(collection.find())
    return render_template("index.html", quotes=quotes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
