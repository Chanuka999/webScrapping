import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://www.google.com/")
search = driver.find_element(By.XPATH,"/html/body/div[2]/div[6]/form/div[1]/div/div[1]/div[2]/div[2]/textarea")
search.send_keys("House of Dragon")
search.send_keys(Keys.ENTER)
time.sleep(4)
check = driver.find_element(By.XPATH, "/html/body/div[3]/div/div[12]/div[4]/div[1]/div[2]/div/div/div[8]/div/div/div/div[1]/div/div/span/a/h3")
check.click()