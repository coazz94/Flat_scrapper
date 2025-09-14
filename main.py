from scraper.functions import *
import pandas as pd


def main():
    links = load_links("config/links.json")
    all_flats = []


    for link in links[2:3]:

        soup = scrap_flat_sites(link["url"])
        save_soup_to_file(soup, filename=link["name"] + ".html")
        return
        entry_filter = link["filters"]["entry_container"]
        data_filter = link["data_fields"]

        # Search directly for entry containers in the whole soup
        entries = soup.find_all(entry_filter["tag"], class_=entry_filter["class"])

        print(entries)
        break
        for entry in entries:
            status_tag = find_tag(entry, data_filter["status"])
            address_tag = find_tag(entry, data_filter["address"])
            district_tag = entry.find(data_filter["district"]["tag"])
            flats_available_tag = find_tag(entry, data_filter["flats_available"])
            option_tag = find_tag(entry, data_filter["option"])
            link_tag = entry.find("a", href=True)
            flat_data = {
                "status": clean_tag_text(status_tag),
                "address": clean_tag_text(address_tag),
                "district": clean_tag_text(district_tag),
                "flats_available": clean_tag_text(flats_available_tag),
                "option": clean_tag_text(option_tag),
                "link": link["prefix"] + link_tag["href"] if link_tag else None,
            }
            all_flats.append(flat_data)

    print(all_flats)


if __name__ == "__main__":
    main()
