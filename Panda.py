import requests
import pandas as pd
from bs4 import BeautifulSoup

url="https://webscraper.io/test-sites/e-commerce/allinone/computers/tablets"
r=requests.get(url)

soup=BeautifulSoup(r.text,"lxml")

names = soup.find_all("a",class_="title")
#print(names)
product_name= []

for i in names:
    name = i.text.strip()
    product_name.append(name)

#print(product_name)

prices = soup.find_all("span",{"itemprop":"price"})
prices_list = []
for i in prices:
    price = i.text.strip()
    prices_list.append(price)

#print(prices_list)

desc = soup.find_all("p",class_="description")
desc_list = []
for i in desc:
    des = i.text.strip()
    desc_list.append(des)

#print(desc_list)

review = soup.find_all("span",{"itemprop":"reviewCount"})
review_list = []

for i in review:
    review = i.text.strip()
    review_list.append(review)

#print(review_list)

df = pd.DataFrame({"Product Name":product_name,"prices":prices_list,"Description":desc_list,"Reviews":review_list})
#print(df)

df.to_excel("products.xlsx")
