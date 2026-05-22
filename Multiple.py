import requests
from bs4 import BeautifulSoup
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

names=[]
prices=[]
desc=[]
reviews=[]
for i in range(1,11):
    url= "https://www.flipkart.com/search?q=mobiles&as=on&as-show=on&otracker=AS_Query_TrendingAutoSuggest_1_0_na_na_na&otracker1=AS_Query_TrendingAutoSuggest_1_0_na_na_na&as-pos=1&as-type=TRENDING&suggestionId=mobiles&requestId=3c6bde79-4b5e-435c-bca9-637e2ac485ef"+str(i)

    r =requests.get(url,headers=headers)
    soup = BeautifulSoup(r.text,"lxml")
    box = soup.find("div",class_="QSCKDh dLgFEE")
        # np = soup.find("a",class_="jgg0SZ").get("href")
        # cnp = "https://www.flipkart.com"+np
        # print(cnp)
    name1 = box.find_all("div",class_="RG5Slk")

    for i in name1:
        name = i.text
        names.append(name)
    #print(len(names))

    price1 = box.find_all("div",class_="hZ3P6w DeU9vF")
    for i in price1:
        price = i.text.strip()
        prices.append(price)

    #print(len(prices))

    desc1 = box.find_all("ul",class_="HwRTzP")
    for i in desc1:
        d = i.text
        desc.append(d)
    #print(len(desc))

    review1 = box.find_all("div",class_="MKiFS6")
    for i in review1:
        review = i.text
        reviews.append(review)
    #print(len(reviews))

df = pd.DataFrame({"Product Name":names,"Product pricess":prices,"Prduct Description":desc,"Product Reviews":reviews})

print(df)
df.to_csv("moblie_produts1.csv")
    # url = cnp
    # r = requests.get(url)
    # soup = BeautifulSoup(r.text,"lxml")










