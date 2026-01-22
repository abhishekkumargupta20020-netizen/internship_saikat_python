import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    headlines = soup.select("span.titleline > a")

    for index, headline in enumerate(headlines[:10], start=1):
        print(f"{index}. {headline.text}")
else:
    print("Failed to fetch data.")
