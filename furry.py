from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
b = webdriver.Chrome()
url = 'https://ru.wikipedia.org/wiki/Hearts_of_Iron_IV'
b.get(url)
sleep(2)
'''elements = b.find_elements('xpath', '//a')
for element in elements:
    print(element.get_attribute('href'))'''
ps = b.find_elements('xpath', '//p')
for p in ps:
    with open('wiki.txt', 'w', encoding = 'UTF-8') as f:
        f.write(p.text) 
ps = b.find_elements('xpath', '//a')
for p in ps:
    with open('wiki.txt', 'a', encoding = 'UTF-8') as f:
        f.write(p.text) 
ps = b.find_elements('xpath', '//img')
for p in ps:
    with open('wikiimg.txt', 'a', encoding = 'UTF-8') as f:
        f.write(p.get_attribute('href')) 

