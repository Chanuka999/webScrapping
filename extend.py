import requests
from bs4 import BeautifulSoup

url="https://webscraper.io/test-sites/e-commerce/allinone/computers/tablets"
r= requests.get(url)

soup = BeautifulSoup(r.text,"lxml")

#boxes = soup.find_all("div",class_="product-wrapper card-body")
#print(len(boxes))

#box = soup.find_all("div",class_="product-wrapper card-body")[3]
#print(box)

# name = box.find("a").text
# desc = box.find("p").text
#
# review = box.find("p",class_="review-count float-end").text
# print(name)
# print(desc)
# print(review)

navbar = soup.find_all("ul",class_="nav nav-second-level")[0]

name = (soup.find("li",class_="active"))
print(name.text)