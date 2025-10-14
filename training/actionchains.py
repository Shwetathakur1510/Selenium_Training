'''
The operations which involve mouse/keyboard, we call them as "low-level" operations.
To perform low level operations in selenium, we go for ActionChains(class)

'''
import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys


opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=opts)

ac_obj = ActionChains(driver)

# ## mouse hovering operations
#
# driver.get("https://www.myntra.com/")
# time.sleep(3)

# men = driver.find_element('xpath','(//a[text()="Men"])[1]')
# ac_obj.move_to_element(men).perform()
# time.sleep(2)
#
# women = driver.find_element('xpath','(//a[text()="Women"])[1]')
# # ac_obj.move_to_element(women).perform()
# # time.sleep(2)
# #
# # kids = driver.find_element('xpath','(//a[text()="Kids"])[1]')
# # ac_obj.move_to_element(kids).perform()
# # time.sleep(2)
# #
# # home = driver.find_element('xpath','(//a[text()="Home"])[1]')
# # ac_obj.move_to_element(home).perform()
# # time.sleep(2)
# #
# # beauty =  driver.find_element('xpath','(//a[text()="Beauty"])[1]')
# # ac_obj.move_to_element(beauty).perform()
# # time.sleep(2)
# #
# # genz = driver.find_element('xpath','(//a[text()="Genz"])[1]')
# # ac_obj.move_to_element(genz).perform()
# # time.sleep(2)

##----------------------------------------------------------------------------------













#################################################################################

## DOUBLE CLICK

# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(2)
#
# ele1 = driver.find_element('xpath','//button[text()="Copy Text"]')
# ac_obj.double_click(ele1).perform()
# time.sleep(2)
#
# ele2 = driver.find_element('xpath','//label[text()="Name:"]')
# ac_obj.click(ele2).perform()
# time.sleep(2)

## RIGHT CLICK

# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(2)
#
# # ac_obj.context_click().perform()
# # time.sleep(2)
#
# ele = driver.find_element('xpath','//h2[text()="Dynamic Button"]')
# ac_obj.context_click(ele).perform()

## SCROLLING OPERATIONS ##########################################

##----------- scroll till specific web-element----------------------

# driver.get("https://www.myntra.com/")
# time.sleep(2)
#
#ele = driver.find_element('xpath', '//a[text()=" ONLINE SHOPPING "]')
#
# ac_obj.scroll_to_element(ele).perform()
# time.sleep(2)
#
# ##--------- page down and page up scrolling-------------------
#
# driver.get("https://www.myntra.com/")
# time.sleep(2)
#
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(2)
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(2)
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(2)
# ac_obj.send_keys(Keys.PAGE_UP).perform()
# time.sleep(2)
# ac_obj.send_keys(Keys.PAGE_UP).perform()
# time.sleep(2)
# #
#
# ##------------scrolling till end and start of application------------------
#
# driver.get("https://www.myntra.com/")
# time.sleep(2)
#
# ac_obj.send_keys(Keys.END).perform()
# time.sleep(2)
#
# ac_obj.send_keys(Keys.HOME).perform()
# time.sleep(2)

###########################################################################################

##-----------------drag and drop---------------------------------

# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(3)
#
# ele = driver.find_element('xpath','//h2[text()="Drag and Drop"]')
# ac_obj.scroll_to_element(ele).perform()
# time.sleep(3)
#
# draggable_ele =  driver.find_element('xpath','//div[@id="draggable"]')
# droppable_ele =  driver.find_element('xpath','//div[@id="droppable"]')
#
# ac_obj.drag_and_drop(draggable_ele, droppable_ele).perform()


#############################################################################################

# driver.get("https://www.myntra.com/")


