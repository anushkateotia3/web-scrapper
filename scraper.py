import requests
from bs4 import BeautifulSoup
from models import db, Quote

def scrape_quotes():
    url = "https://quotes.toscrape.com/"
    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    scraped_data = []

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text

        scraped_data.append({
            "text": text,
            "author": author
        })

    return scraped_data


def save_quotes(data):
    for item in data:
        existing_quote = Quote.query.filter_by(
            text=item["text"],
            author=item["author"]
        ).first()

        if not existing_quote:
            quote = Quote(
                text=item["text"],
                author=item["author"]
            )
            db.session.add(quote)

    db.session.commit()
