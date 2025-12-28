from time import sleep
from selenium import webdriver

knot = 3

driver = webdriver.Chrome()
urls = [
    'https://www.google.com/',
    'https://www.yuotube.com/',
    '',
    23,
    'htps://algoritmika.org/ru',
    'ftp://algotitmka.org/ru'
]
for url in urls:
    try:
        driver.get(url)
    except:
        print('Error')
    sleep(knot)