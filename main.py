# 46 Spotify Playlist

import requests
from bs4 import BeautifulSoup


BILLBOARD_URL = "https://www.billboard.com/charts/hot-100"

HEADER = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
}

date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")
# date = "1993-05-01"
date_url = f"{BILLBOARD_URL}/{date}"

response = requests.get(url=date_url, headers=HEADER)
data = BeautifulSoup(response.text, features="html.parser")

titles = data.find_all(name="ul", class_="o-chart-results-list-row")

i = 1
for item in titles:
    title = item.find(name="h3").getText().strip()    

    author = item.find(name="h3").find_next_sibling(name="span")
    atag = author.find("a")
    if not atag:
        author = author.getText().strip()
    else:
        author = atag.getText().strip()    
    print(f"{i}: {title} ({author.strip()})")
    i += 1
