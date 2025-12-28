from time import sleep
from selenium import webdriver

driver = webdriver.Chrome()
url = 'https://algoritmika.by/by'
driver.get(url)
sleep(3)
driver.refresh()
sleep(3)
driver.get_screenshot_as_file('image.png')
sleep(3)
driver.forward()
sleep(3)
driver.back()
sleep(3)
driver.close()
sleep(3)
driver.get(url)
sleep(3)
driver.quit()
sleep(3)