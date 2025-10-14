'''
tag name:- we can locate the web elements using tag name.
           But it will consider only the first occurrence.
           Many web elements will have the same tag name.So it is not very good to use
'''



import time
from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)

driver.get('https://www.instagram.com/')
time.sleep(3)

driver.find_element('tag name','input').send_keys("Radha")
time.sleep(1)
driver.find_element('tag name','input').send_keys("Radha")
