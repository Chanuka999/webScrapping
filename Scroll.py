from selenium import webdriver
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://www.google.com/search?sca_esv=525e608177515078&sxsrf=ANbL-n6ZtSzYm3ng-24vrB7iu6VahkqgqQ:1779435751123&udm=2&fbs=ADc_l-aN0CWEZBOHjofHoaMMDiKpaEWjvZ2Py1XXV8d8KvlI3vWUtYx0DZdicpfE1faGYenqWn-q4MFiFFtvJjTKeAVxFEuu2a6K2e-w9K5a_rZUOKxN7GNvRdaInfJRF7OwgNushG80qqNo-Cb6l01uKv6wgFSGiod71s7qjTf6XArIrJWJvhX5z4LB2sYxLX0O05uHO5LfzmySjeP-TZn0aQF5-clYPg&q=car&sa=X&ved=2ahUKEwjhreLessyUAxVc3TgGHYp0NVcQtKgLegQIFhAB&biw=1366&bih=641&dpr=1")
height = driver.execute_script("return document.body.scrollHeight")
print(height)
while True:
 driver.execute_script("window.scrollBy(0, document.body.scrollHeight)")