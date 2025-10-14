# launching browser

from selenium import webdriver
import time

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)
time.sleep(5)

# launching application
driver.get('https://www.myntra.com/')
time.sleep(3)

# maximize window
driver.maximize_window()
time.sleep(3)

# # to go back
# driver.back()
#
# # to go forward
# driver.forward()
#
# # to refresh
# driver.refresh()
#
# # fullscreen window
# driver.fullscreen_window()
# time.sleep(3)
#
# # minimize window
# driver.minimize_window()
#
#
# ##
# print(driver.current_url)
# print(driver.title)
# print(driver.name)

# to take screenshot
#driver.save_screenshot('myntra_ss.png')
driver.save_screenshot(r'C:\Users\hp\PycharmProjects\Selenium_Training\screenshot\myn_ss.png')

# close browser
driver.close()

