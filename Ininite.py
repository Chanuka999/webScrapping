from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.common.by import By
import time

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

while True:
    driver.get("https://www.ajio.com/s/footwear-4792-56591?query=%3Arelevance%3Agenderfilter%3AMen%3Al1l3nestedcategory%3AMen%20-%20Formal%20Shoes&curated=true&curatedid=footwear-4792-56591&gridColumns=3&segmentIds=&userClusterId=nontransacted%7Cp_null%2Cfalse%2Cunisex%2Cnoasp")
    time.sleep(4)
    height = driver.execute_script("return document.body.scrollHeight")
    print(height)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    new_height = driver.execute_script("return document.body.scrollHeight")
    if height == new_height:
        break