import time

# ## time.sleep()
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\loading.html')
# time.sleep(20)
# driver.find_element('xpath', '//input[@name="fname"]').send_keys('Shweta')
# time.sleep(1)
# driver.find_element('xpath', '//input[@name="lname"]').send_keys('thakur')
#
###################################################################################################

# ## implicit_wait
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.implicitly_wait(30)
#
# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\loading.html')
#
# driver.find_element('xpath', '//input[@name="fname"]').send_keys('Shweta')
# time.sleep(1)
# driver.find_element('xpath', '//input[@name="lname"]').send_keys('Thakur')

###################################################################################################


# from selenium import webdriver
# from selenium.webdriver.support.wait import WebDriverWait
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
# driver.implicitly_wait(30)
#
# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\loading.html')
#
#
# driver.find_element('xpath', '//input[@name="fname"]').send_keys('Shweta')
# driver.find_element('xpath', '//input[@name="lname"]').send_keys('thakur')

###################################################################################################

# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
#
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver= webdriver.Chrome(opts)
#
# wait_obj = WebDriverWait(driver, 10)
#
# driver.get("https://www.saucedemo.com/")
# time.sleep(2)
#
# driver.find_element('id','user-name').send_keys('standard_user')
# time.sleep(2)
# driver.find_element('id','password').send_keys('secret_sauce')
# time.sleep(2)
# driver.find_element('id','login-button').click()
#
# try:
#     wait_obj.until(expected_conditions.visibility_of_element_located(('xpath','//span[text()="Products"]')))
#     print("successful login")
# except:
#     print("unsuccessful login")
#
#
# # else:
# #     driver.find_element('xpath','//span[text()="Products"]').click()
#
#############################################################################################################
# Explicit wait
#
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# wait_obj = WebDriverWait(driver, 30)
#
# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\loading.html')
#
# wait_obj.until(expected_conditions.visibility_of_element_located(('xpath', '//div[contains(text(), "FirstName")]')))
#
# driver.find_element('xpath', '//input[@name="fname"]').send_keys('Shweta')
# driver.find_element('xpath', '//input[@name="lname"]').send_keys('Thakur')

#######################################################################################################################

## Eg2
## time.sleep()

# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\progressbar.html')
# time.sleep(2)
#
# driver.find_element('xpath', '//button[text()="Click Me"]').click()
# time.sleep(40)
# driver.find_element('xpath', '//button[text()="Click Me"]').click()

###################################################################################################
## Eg2
## implicit_wait
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
# driver.implicitly_wait(50)
#
# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\progressbar.html')
# time.sleep(2)
#
# driver.find_element('xpath', '//button[text()="Click Me"]').click()
# driver.find_element('xpath', '//div[text()="100%"]')
# time.sleep(1)
# driver.find_element('xpath', '//button[text()="Click Me"]').click()


###################################################################################################

## Eg3
## explicit_wait
#
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
wait_obj = WebDriverWait(driver, 50)

driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\progressbar.html')
time.sleep(2)

driver.find_element('xpath', '//button[text()="Click Me"]').click()
wait_obj.until(expected_conditions.visibility_of_element_located(('xpath', '//div[text()="100%"]')))
time.sleep(1)
driver.find_element('xpath', '//button[text()="Click Me"]').click()

###################################################################################################

