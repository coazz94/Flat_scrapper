import requests

# from bs4 import BeautifulSoup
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


def find_tag_selenium(parent, field):
    if not field or not field.get("tag"):
        return None
    elements = parent.find_elements(By.TAG_NAME, field["tag"])
    if "class" in field and field["class"]:
        elements = [
            el for el in elements if field["class"] in el.get_attribute("class")
        ]
    return elements[0] if elements else None


def clean_tag_text_selenium(tag):
    return tag.text.strip() if tag else None
