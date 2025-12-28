from selenium import webdriver
from selenium.webdriver.common.by import By

from time import sleep

br = webdriver.Chrome()
url = 'https://kinogo.ec/filmy/'
br.get(url)
sleep(0.1)
pars = br.find_elements('xpath', '//*[@div]/select/form/div/div/h2')
for i in range(50):
    print(pars)