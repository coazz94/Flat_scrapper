import requests
from bs4 import BeautifulSoup
import pandas as pd


def load_links(json_path):
    import json

    with open(json_path, "r") as f:
        return json.load(f)


def scrap_flat_sites(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    return soup


def find_tag(entry, field):
    try:
        return entry.find(field["tag"], class_=field.get("class"))
    except:
        return None


def clean_tag_text(tag):
    return tag.text.strip().replace("\n", "-") if tag else None


def save_soup_to_file(soup, filename="soup.html", path="data/soups/"):
    with open(path + filename, "w", encoding="utf-8") as file:
        file.write(str(soup))
    print(f"Soup saved to {filename}")
