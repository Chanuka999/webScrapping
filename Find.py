from traceback import print_tb

import requests

from bs4 import BeautifulSoup

url="https://webscraper.io/test-sites/e-commerce/allinone"
r=requests.get(url)

soup=BeautifulSoup(r.text,"lxml")
price =(soup.find("span",{"itemprop":"price"}))
print(price.string)

des= (soup.find("p",{"class":"description card-text"}))
print(des.string)

a = (soup.find("p", class_="description card-text"))
print(a.string)