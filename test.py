from scraper.functions import *
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options  # Changed to Edge options


URL = "https://www.gesiba.at/immobilien/wohnungen?filter%5Bbetreuung%5D=0"


def main():
    edge_options = Options()
    edge_options.add_argument("--headless")
    driver = webdriver.Edge(options=edge_options)
    driver.get(URL)
    time.sleep(3)  # Wait for page to load

    print(driver.title)

    # # Beispiel: Alle Wohnungsangebote scrapen
    # flats = []
    # # Passe den Selector ggf. an die tatsächliche Struktur der Seite an
    # offers = driver.find_elements(
    #     By.CSS_SELECTOR, ".immobilien-listing .immobilien-listing__item"
    # )
    # for offer in offers:
    #     title = offer.find_element(By.CSS_SELECTOR, ".immobilien-listing__title").text
    #     address = offer.find_element(
    #         By.CSS_SELECTOR, ".immobilien-listing__address"
    #     ).text
    #     details = offer.find_element(
    #         By.CSS_SELECTOR, ".immobilien-listing__details"
    #     ).text
    #     flats.append({"Titel": title, "Adresse": address, "Details": details})

    driver.quit()


if __name__ == "__main__":
    main()
