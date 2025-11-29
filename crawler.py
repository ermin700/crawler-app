import requests
from bs4 import BeautifulSoup
import os
from pymongo import MongoClient

# Get environment variables
TARGET_URL = os.getenv("TARGET_URL", "https://quotes.toscrape.com/")
MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017/")
DB_NAME = os.getenv("DB_NAME", "crawlerdb")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "links")

# Connect to MongoDB
client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

def crawl(url):
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(response.text, "html.parser")
    links = [a["href"] for a in soup.find_all("a", href=True)]
    return links

def main():
    links = crawl(TARGET_URL)
    for link in links:
        collection.update_one(
            {"url": link}, {"$set": {"url": link}}, upsert=True
        )
    print(f"Crawled {len(links)} links from {TARGET_URL}")

if __name__ == "__main__":
    main()
