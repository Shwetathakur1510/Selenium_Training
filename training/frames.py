'''
iframes: The application present inside another application, we call it as iframe
         tag name of an iframe is always i-frame

         Steps to handle Iframes
         * Locate the frames
         * switch the drivers from parent frame to the child frame
           Syntax:-- driver.switch_to.frame(frame)
         * perform the operation in the frame
         * once we are done performing operation, we have to switch back to parent frame
'''


import time

# ## EG1
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\iframe.html')
# time.sleep(2)
#
# ## locate the frame
# frame1 = driver.find_element('xpath', '//iframe[@id="FR1"]')
#
# ## Switch the driver from the parent frame to the child frame
# driver.switch_to.frame(frame1)
#
# ## Perform the operations in the frame
# driver.find_element('xpath', '//input[@id="small-searchterms"]').send_keys('books')
# time.sleep(2)
#
# ## switch back to the parent frame
# driver.switch_to.parent_frame()
# time.sleep(2)
#
# ## Locate frame2
# frame2 = driver.find_element('xpath', '//iframe[@id="FR2"]')
#
# ## Switch the driver from the parent frame to the child frame
# driver.switch_to.frame(frame2)
#
# ## Perform the operations in the frame
# driver.find_element('xpath', '//input[@id="search_form"]').send_keys('Vehicle insurance')
#
# ## switch back to the parent frame
# driver.switch_to.parent_frame()


#############################################################################################################

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.implicitly_wait(10)
ac_obj = ActionChains(driver)

driver.get('https://www.linkedin.com')
time.sleep(2)

## locate the google frame
google_frame = driver.find_element('xpath', '//iframe[@title="Sign in with Google Button"]')

## switch the driver to the frame
driver.switch_to.frame(google_frame)

## perform the operations inside the frame
driver.find_element('xpath', '//span[text()="Continue with Google"]').click()

## switch the driver back to the parent frame
driver.switch_to.parent_frame()
time.sleep(2)

## scroll down until youtube frame is visible
ele = driver.find_element('xpath', '//h2[contains(text(), "Join your colleagues")]')
ac_obj.scroll_to_element(ele).perform()
time.sleep(2)

## locate the youtube frame
youtube_frame = driver.find_element('xpath', '//iframe[@title="Gayatri Iyer: In it to chase my dream | #InItTogether"]')

## switch the driver to the youtube frame
driver.switch_to.frame(youtube_frame)

## perform the operations inside the frame
driver.find_element('xpath', '//button[@title="Play"]').click()

## switch back to the parent frame
driver.switch_to.parent_frame()















