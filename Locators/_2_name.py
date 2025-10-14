import time
from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)

driver.get('https://www.instagram.com/')
time.sleep(3)

driver.find_element('name','username').send_keys("Radha@123")
time.sleep(1)

driver.find_element(  "name",  "password").send_keys("12345")
time.sleep(1)

# driver.find_element('xpath','//*[@id="loginForm"]/div[1]/div[3]').click()
# time.sleep(1)