import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)


driver = webdriver.Chrome(options=chrome_options)


driver.get("https://www.google.com/")
time.sleep(2)
search = driver.find_element(By.XPATH, "/html/body/div[2]/div[6]/form/div[1]/div/div[1]/div[2]/div[2]/textarea")
search.send_keys("w3School")
search.send_keys(Keys.ENTER)

