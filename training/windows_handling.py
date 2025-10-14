import time

## Eg1
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(options=opts)
#
# driver.get('http://demowebshop.tricentis.com/')
# time.sleep(2)
#
# ## clicking on Google+(footer)
# driver.find_element('xpath','//a[text()="Google+"]').click() ## opens new tab
# time.sleep(2)
#
# ## Initialize window handles
# handles = driver.window_handles
# print(handles)              ## [parent window, child window]
#
# ## handle[0] --> parent window
# ## handle[1] --> child window
#
#
# ## switching driver from parent to child window
# driver.switch_to.window(handles[1])
# time.sleep(2)
#
# ## performing the operations in the child window
# driver.find_element('xpath','//input[@placeholder="Search blog"]').send_keys('Google pixel 10')
# time.sleep(2)
#
# ## switching back to parent window
# driver.switch_to.window(handles[0])
# time.sleep(2)
#
# ## click on YouTube
# driver.find_element('xpath','//a[text()="YouTube"]').click()
# time.sleep(2)
#
# ## Initialize window_handles
# handles2 = driver.window_handles
# print(handles2)        ## [parent, child1, child2]
#
# ## switch the driver to the child 2
# driver.switch_to.window(handles2[2])
# time.sleep(2)
#
# ## performing operations in child2 window
# driver.find_element('xpath','//input[@placeholder="Search"]"]').send_keys('python selenium')

######################################################################################

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
opts.add_argument("--disable-notifications")
driver = webdriver.Chrome(options=opts)

ac_obj = ActionChains(driver)

driver.get("https://www.myntra.com/")
time.sleep(2)

home = driver.find_element('xpath','(//a[text()="Home"])[1]')
ac_obj.move_to_element(home).perform()
time.sleep(2)

driver.find_element('xpath','//a[text()="Pooja Essentials"]').click()
time.sleep(2)

## select item
driver.find_element('xpath','//h4[@class="product-product"]').click()
time.sleep(2)

handles = driver.window_handles
print(handles)          #[parent,child]

## switch driver to child window
driver.switch_to.window(handles[1])
time.sleep(2)

## adding product to bag
driver.find_element('xpath','//div[text()="ADD TO BAG"]').click()
time.sleep(2)

## switch back to parent window
driver.switch_to.window(handles[0])
time.sleep(2)

## select item
driver.find_element('xpath','(//h4[@class="product-product"])[3]').click()
time.sleep(2)

handles2 = driver.window_handles
print(handles2)     ##[parent, child1, child2]

## switch to child window
driver.switch_to.window(handles2[2])

## add product
driver.find_element('xpath','//div[text()="ADD TO BAG"]').click()
time.sleep(2)

## switch to parent window
driver.switch_to.window(handles2[0])


