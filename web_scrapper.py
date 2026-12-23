import requests
from bs4 import BeautifulSoup
import json

# Website to scrape
url = "https://quotes.toscrape.com/"

# Send HTTP request
response = requests.get(url, timeout=15)
response.raise_for_status()

# Read HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Extract quotes
quotes_data = []

quotes = soup.find_all("div", class_="quote")

for quote in quotes:
    text = quote.find("span", class_="text").get_text(strip=True)
    author = quote.find("small", class_="author").get_text(strip=True)

    tags = [
        tag.get_text(strip=True)
        for tag in quote.find_all("a", class_="tag")
    ]

    quotes_data.append({
        "quote": text,
        "author": author,
        "tags": tags
    })

# Save as JSON
with open("quotes.json", "w", encoding="utf-8") as file:
    json.dump(quotes_data, file, indent=4, ensure_ascii=False)

# Save as text
with open("quotes.txt", "w", encoding="utf-8") as file:
    for item in quotes_data:
        file.write(item["quote"] + "\n")
        file.write("Author: " + item["author"] + "\n\n")

print("Scraping completed successfully!")
print("Total quotes extracted:", len(quotes_data))
print("Data saved in quotes.json and quotes.txt")