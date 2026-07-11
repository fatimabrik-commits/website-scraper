import requests
from bs4 import BeautifulSoup
import csv

# Ask the user for a website URL
url = input("Enter website URL: ")

try:
    # Download the webpage
    response = requests.get(url)
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Get page title
    title = soup.title.string if soup.title else "No Title"

    print(f"\nWebsite Title: {title}\n")

    print("-" * 50)
    print("Links found:")
    print("-" * 50)

    # Save links to CSV
    with open("links.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Link Text", "URL"])

        for link in soup.find_all("a"):
            text = link.get_text(strip=True)
            href = link.get("href")

            if href:
                print(f"{text} -> {href}")
                writer.writerow([text, href])

    print("\nLinks saved successfully to links.csv")

except Exception as e:
    print("Error:", e)