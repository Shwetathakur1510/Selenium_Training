import time
from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)

driver.get('https://www.saucedemo.com/')
time.sleep(3)

driver.find_element( "id",  "user-name").send_keys("problem_user")
time.sleep(1)

driver.find_element(  "id",  "password").send_keys("secret_sauce")
time.sleep(1)

driver.find_element( 'id',  'login-button').click()
time.sleep(4)

driver.find_element( 'id', 'react-burger-menu-btn').click()
time.sleep(1)

driver.find_element( 'id', 'logout_sidebar_link').click()





# Eg 2
###############################################################################
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(3)
# driver.find_element('id','name').send_keys('Krishna')
# time.sleep(1)
# driver.find_element('id','email').send_keys('Krishna123@gmail.com')
# time.sleep(1)
# driver.find_element('id','phone').send_keys('9999999999')
# time.sleep(1)
# driver.find_element('id','male').click()
# time.sleep(1)
# driver.find_element('id','wednesday').click()
# time.sleep(1)