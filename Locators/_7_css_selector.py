'''
css selector:- To locate web elements using any attribute, we go for css selector
               SYNTAX:-  tagname[attr_name="attr_value"]

DRAWBACKS: i) Indexing is not possible
           ii) Cannot locate text using css selector
           iii)

'''




import time
from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)


# driver.get('https://www.saucedemo.com/')
# time.sleep(3)
#
# driver.find_element('css selector','input[placeholder="Username"]').send_keys('standard_user')
# time.sleep(1)
# driver.find_element('css selector','input[placeholder="Password"]').send_keys('secret_sauce')
# time.sleep(1)
# driver.find_element('css selector','input[type="submit"]').click()
#









########################################################################################################
#Eg2

# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(3)
#
# driver.find_element('css selector','input[name="firstname"]').send_keys('Ram')
# time.sleep(1)
# driver.find_element('css selector','input[name="lastname"]').send_keys('Thakur')
# time.sleep(1)
# driver.find_element('css selector','input[aria-label="Mobile number or email address"]').send_keys('9571286585')
# time.sleep(1)
# driver.find_element('css selector','input[data-type="password"]').send_keys('215661')
# time.sleep(1)


########################################################################################################
#Eg3

# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(3)
#
# driver.find_element('css selector','input[type="text"]').send_keys('Thakur')
# time.sleep(1)
# driver.find_element('css selector','input[type="text"]').send_keys('9571286585')
# time.sleep(1)
#
# # multiple ocurrence