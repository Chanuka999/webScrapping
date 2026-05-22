from bs4 import element
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time



chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://www.google.com/")




element = WebDriverWait(driver,10).until(EC.presence_of_element_located(By.XPATH,"/html/body/div[2]/div[6]/form/div[1]/div/div[1]/div[2]/div[2]/textarea"))
search = driver.find_element(By.XPATH, "/html/body/div[2]/div[6]/form/div[1]/div/div[1]/div[2]/div[2]/textarea")
search.send_keys("neymar junior")
search.send_keys(Keys.ENTER)