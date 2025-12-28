from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
url = 'https://github.com/login'
driver.get(url)
a = driver.find_element(By.ID, "login_field")
a.send_keys('ktmrxss')
b = driver.find_element(By.ID, "password")
b.send_keys('Plus375291305081')
c = driver.find_element(By.LINK_TEXT, "commit")
c.click()



sleep(100)