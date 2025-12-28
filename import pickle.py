import pickle
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
br = webdriver.Chrome()
meta_info_len = 0
url = 'https://www.youtube.com/channel/UCwB76KkLHF8Na3MhUeWyPgw'
br.get(url)
sleep(5)
page = br.find_elements('xpath', '//*[@id="content"]')
while meta_info_len!=len(page):
    meta_info_len=len(page)
    br.find_element('xpath', '/html/body').send_keys(Keys.CONTROL + Keys.END)
    sleep(3)
    page = br.find_elements('xpath','//*[@id="content"]' )
lst = []
for info in page:
    lst.append(info.text)

with open('data.pickle', 'wb') as f:
    pickle.dump(lst, f)



