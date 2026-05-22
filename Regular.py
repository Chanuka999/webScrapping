import requests
from bs4 import BeautifulSoup
import re

url="https://webscraper.io/test-sites/e-commerce/allinone"
r=requests.get(url)

soup = BeautifulSoup(r.text,"lxml")

#data = soup.find_all(string="Asus ROG Strix...")
data = soup.find_all(string = re.compile("Asus"))
print(data)
