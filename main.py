from scraper.functions import *
import pandas as pd
import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup


def main():
    links = load_links("config/links.json")
    all_flats = []

    # Set up Selenium WebDriver (headless mode)
    edge_options = Options()
    edge_options.add_argument("--headless")
    driver = webdriver.Edge(options=edge_options)

    for link in links:  # Process only the first link for now
        # load the page
        driver.get(link["url"])
        # Wait for page to load
        time.sleep(10)
        # Check if page loaded correctly
        html_content = driver.page_source
        if len(html_content) < 1000:
            print("Page did not load correctly, skipping...")
            break
        print(f"\n{link['name']} Page loaded\n")

        # setup filters and data fields
        entry_filter = link["filters"]["entry_container"]
        data_filter = link["data_fields"]

        # load soup and load entries
        soup = BeautifulSoup(html_content, "html.parser")
        entries = soup.find_all(entry_filter["tag"], class_=entry_filter["class"])

        # loop through entries and extract data
        for entry in entries:
            status_tag = find_tag(entry, data_filter["status"])
            address_tag = find_tag(entry, data_filter["address"])
            district_tag = find_tag(entry, data_filter["district"])
            flats_available_tag = find_tag(entry, data_filter["flats_available"])
            option_tag = find_tag(entry, data_filter["option"])
            link_tag = entry.find("a", href=True)

            # add data to list
            flat_data = {
                "status": clean_tag_text(status_tag),
                "address": clean_tag_text(address_tag),
                "district": clean_tag_text(district_tag),
                "flats_available": clean_tag_text(flats_available_tag),
                "option": clean_tag_text(option_tag),
                "link": link["prefix"] + link_tag["href"] if link_tag else None,
            }
            all_flats.append(flat_data)

    # save data to csv
    save_to_excel(all_flats, "result/flats.xlsx")
    driver.quit()


if __name__ == "__main__":
    main()
