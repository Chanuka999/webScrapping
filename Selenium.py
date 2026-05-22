import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


chrome_options = Options()
chrome_options.add_experimental_option("detach", True)


driver = webdriver.Chrome(options=chrome_options)


driver.get("https://www.tutorialsfreak.com/")


time.sleep(2)


element = driver.find_element(By.XPATH, "//button[contains(text(), 'Start Learning!')]")
driver.execute_script("arguments[0].click();", element)
time.sleep(2)
element1 = driver.find_element(By.XPATH,'//*[@id="__next"]/div[2]/div[2]/section/div/div[2]/div[1]/div/ul/li[7]/a')
driver.execute_script("arguments[0].click();", element1)