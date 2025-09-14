# import requests
import html
import re

# from bs4 import BeautifulSoup
import pandas as pd


def load_links(json_path):
    import json

    with open(json_path, "r") as f:
        return json.load(f)


# def scrap_flat_sites(url):
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, "html.parser")
#     return soup


def find_tag(entry, field):
    tag = field.get("tag")
    class_name = field.get("class")
    if tag and class_name:
        return entry.find(tag, class_=class_name)
    elif tag:
        return entry.find(tag)
    else:
        return None


def clean_tag_text(tag):
    if not tag:
        return None
    text = tag.get_text(separator=" ", strip=True)
    text = html.unescape(text)  # wandelt HTML-Entities in normale Zeichen um
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# def flat_available_filter(text):
#     match = re.search(r"(\d+)\s*/\s*(\d+)", text)
#     if match:
#         return f"{match.group(1)}/{match.group(2)}"
#     return None


def save_soup_to_file(soup, filename="soup", path="data/soups/"):
    with open(path + filename + ".html", "w", encoding="utf-8") as file:
        file.write(str(soup))
    print(f"Soup saved to {filename}")


def save_to_excel(data, filename):
    """Save list of dictionaries to an Excel file."""
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
