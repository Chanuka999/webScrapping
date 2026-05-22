import requests
from bs4 import BeautifulSoup

url="https://webscraper.io/test-sites/e-commerce/allinone"
r=requests.get(url)

soup = BeautifulSoup(r.text,"lxml")

prices = soup.find_all("span",{"itemprop":"price"})
#print(len(prices))
print(prices[2])

des = soup.find_all("p",class_="description card-text")
print(des[2])

# for i in prices:
#     print(i.text)

