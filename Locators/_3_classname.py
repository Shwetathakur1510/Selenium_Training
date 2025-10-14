'''


class name is not unique
In case of multiple occurences, "class name" locator will consider
first occurrence
class name cannot locate the spaces. If we have spaces then replace that with dot(.).

'''

import time
from selenium import webdriver
from selenium.webdriver import Keys

driver = webdriver.Firefox()

# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
# driver.find_element('class name', 'ico-register').click()
# time.sleep(2)
# driver.find_element('class name', 'ico-login').click()
# time.sleep(2)
# driver.find_element('class name', 'cart-label').click()
# time.sleep(2)



#########################################################################
# Eg2

# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(3)
# driver.find_element('class name','form-control').send_keys('Shweta')
# time.sleep(1)
# driver.find_element('class name','form-control').send_keys('abc@123')
# time.sleep(1)

# Both data will be filled in the same textbox
# In case of multiple occurences, "class name" locator will consider first occurrence


##########################################################################
# Eg3
driver.get('https://www.facebook.com/reg/?entry_point=login&next=')
time.sleep(3)
#
#driver.find_element('class name', 'inputtext _58mg _5dba _2ph-').send_keys("Radha")
#
# To handle error we replace space with dot(.)
driver.find_element('class name', 'inputtext._58mg._5dba._2ph-').send_keys("Radha")


