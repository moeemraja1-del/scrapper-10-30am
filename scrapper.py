import requests
from bs4 import BeautifulSoup
import json

url="http://books.toscrape.com/"

def scrape_books(url):
    response= requests.get(url)
    if response.status_code !=200:
        print("Error while fetching data....")
        return
    response.encoding= response.apparent_encoding
    # print(response.text)
    all_books = []
    soup=BeautifulSoup(response.text,"html.parser")
    books=soup.find_all("article",class_="product_pod")
    for book in books:
        title = book.h3.a['title']
        print(title)
        price_text=book.find("p",class_="price_color").text
        currency=price_text[0]
        price = float(price_text[1:])
        all_books.appends(
            {
                "title":title,
                "currency":currency,
                "price":price,
            }
        )
    return all_books

    books =scrape_books(url)
with open("books.json","w") as f:
    import json
    json.dumps(all_books,f,indent=4,ensure_ascii=False)