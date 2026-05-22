import requests

from bs4 import BeautifulSoup

url="https://webscraper.io/test-sites/e-commerce/allinone"
r=requests.get(url)
#print(r.text)

soup = BeautifulSoup(r.text,"lxml")
#tap = soup.header
#atb = (tap.attrs)
#print(atb["role"])

tag = soup.header.div.a.button.span
print(tag.string)