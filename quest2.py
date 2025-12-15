import requests
from bs4 import BeautifulSoup
import json
import time

BASE_URL = "http://quotes.toscrape.com"


def get_soup(url):
    response = requests.get(url)
    return BeautifulSoup(response.text, "lxml")


all_quotes = []
authors_data = {}
next_page = "/"


while next_page:
    print(f"Розпоченаємо скрап сторінки: {BASE_URL + next_page}")
    soup = get_soup(BASE_URL + next_page)

    quotes = soup.find_all("div", class_="quote")

    for q in quotes:
        quote = q.find("span", class_="text").get_text(strip=True)
        author = q.find("small", class_="author").get_text(strip=True)
        tags = [t.get_text(strip=True) for t in q.find_all("a", class_="tag")]
        author_page = q.find("a")["href"]

        all_quotes.append({
            "quote": quote,
            "author": author,
            "tags": tags
        })

        if author not in authors_data:
            author_url = BASE_URL + author_page
            author_soup = get_soup(author_url)

            born_date = author_soup.find("span", class_="author-born-date").get_text(strip=True)
            born_location = author_soup.find("span", class_="author-born-location").get_text(strip=True)
            description = author_soup.find("div", class_="author-description").get_text(strip=True)

            authors_data[author] = {
                "fullname": author,
                "born_date": born_date,
                "born_location": born_location,
                "description": description
            }

            # робимо затрімку щоб не вилітав сайт, або не блокував
            time.sleep(0.5)

    next_btn = soup.find("li", class_="next")
    next_page = next_btn.find("a")["href"] if next_btn else None


# Сберігаємо цитати в quotes.json
with open("quotes.json", "w", encoding="utf-8") as f:
    json.dump(all_quotes, f, ensure_ascii=False, indent=4)

# Сберігаємо авторів в authors.json
with open("authors.json", "w", encoding="utf-8") as f:
    json.dump(authors_data, f, ensure_ascii=False, indent=4)

print("Парс закінчився, файли створено та заповнено.")
