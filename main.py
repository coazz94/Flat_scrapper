from scraper.functions import *
import pandas as pd
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def main():
    links = load_links("config/links.json")
    all_flats = []

    # Set up Selenium WebDriver (headless mode)
    edge_options = Options()
    edge_options.add_argument("--headless")
    driver = webdriver.Edge(options=edge_options)

    for link in links[0:1]:  # Process only the first link for now
        # setup filters and data fields
        entry_filter = link["filters"]["entry_container"]
        data_filter = link["data_fields"]
        # load the page
        driver.get(link["url"])
        # Wait for page to load
        time.sleep(10)
        # Check if page loaded correctly
        if len(driver.page_source) < 1000:
            print("Page did not load correctly, skipping...")
            break
        print("Page loaded, extracting entries...")

        # Load entries using the specified filter
        entries = driver.find_elements(
            By.CSS_SELECTOR, entry_filter["tag"] + "." + entry_filter["class"]
        )

        # If no entries found, skip to next link
        if not entries:
            print("No entries found, skipping...")
            break
        # if entries found, print how many
        print(len(entries), "entries found.")

        for entry in entries:
            print(entry.get_attribute("innerHTML"))
            break

            # Use Selenium's find_element(s) for each field
            status_tag = entry.find_element(
                By.CSS_SELECTOR,
                data_filter["status"]["tag"] + "." + data_filter["status"]["class"],
            )
            print("STATUS TAG:::::\n", status_tag.text)

            break

            address_tag = find_tag_selenium(entry, data_filter["address"])
            district_tag = (
                entry.find_element(By.TAG_NAME, data_filter["district"]["tag"])
                if data_filter["district"]["tag"]
                else None
            )
            flats_available_tag = find_tag_selenium(
                entry, data_filter["flats_available"]
            )
            option_tag = find_tag_selenium(entry, data_filter["option"])
            link_tag = (
                entry.find_element(By.TAG_NAME, "a")
                if entry.find_elements(By.TAG_NAME, "a")
                else None
            )

            flat_data = {
                "status": clean_tag_text_selenium(status_tag),
                "address": clean_tag_text_selenium(address_tag),
                "district": clean_tag_text_selenium(district_tag),
                "flats_available": clean_tag_text_selenium(flats_available_tag),
                "option": clean_tag_text_selenium(option_tag),
                "link": (
                    link["prefix"] + link_tag.get_attribute("href")
                    if link_tag
                    else None
                ),
            }
            all_flats.append(flat_data)

    driver.quit()
    print(all_flats)


# Helper functions for Selenium elements


if __name__ == "__main__":
    main()
