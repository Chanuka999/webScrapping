from wsgiref import headers

import requests
from bs4 import BeautifulSoup
import pandas as pd

url="https://www.iplt20.com/auction/2022"
r=requests.get(url)
soup = BeautifulSoup(r.text,"lxml")

table = soup.find("table",class_="ih-td-tab w-100 auction-tbl")
header = table.find_all("th")

titles = []
for i in header:
    title=i.text.strip()
    titles.append(title)

df = pd.DataFrame(columns=titles)

rows = table.find_all("tr")

for i in rows[1:]:
    data = i.find_all("td")
    row = [tr.text.strip() for tr in data]
    l = len(df)
    df.loc[l] = row

print(df)

df.to_csv("Tata_IPL_auction_2022.csv")