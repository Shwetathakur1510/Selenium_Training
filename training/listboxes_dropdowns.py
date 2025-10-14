'''
If tag name of dropdown is "select" then it is "standard listbox"

There are 2 types of listboxes:
i) single select listbox
ii) multiple select listbox



'''


import time

# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(options=opts)

# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\demo.html')
# time.sleep(2)
#
# listbox = driver.find_element('xpath','//select[@id="standard_cars"]')
# select_obj = Select(listbox)

## select_by_index
# select_obj.select_by_index(4)
# time.sleep(2)
# select_obj.select_by_index(5)
# time.sleep(2)
# select_obj.select_by_index(8)
# time.sleep(2)
# select_obj.select_by_index(20)
# time.sleep(2)

## select by value
# select_obj.select_by_value('bmw')
# time.sleep(2)
# select_obj.select_by_value('for')
# time.sleep(2)
# select_obj.select_by_value('toy')
# time.sleep(2)
# select_obj.select_by_value('min')
# time.sleep(2)

## select_by_visible_text
# select_obj.select_by_visible_text('Nissan')
# time.sleep(2)
# select_obj.select_by_visible_text('Honda')
# time.sleep(2)
# select_obj.select_by_visible_text('BMW')
# time.sleep(2)

#####################################################################
## multi select list boxes


# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(options=opts)

# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\demo.html')
# time.sleep(2)
#
# multi_listbox = driver.find_element('xpath','//select[@id="multiple_cars"]')
# select_obj = Select(multi_listbox)

## select_by_index
# select_obj.select_by_index(2)
# time.sleep(2)
# select_obj.select_by_index(2)
# time.sleep(2)
# select_obj.select_by_index(2)
# time.sleep(2)

## select_by_value
# select_obj.select_by_value('aud')
# time.sleep(2)
# select_obj.select_by_value('bmw')
# time.sleep(2)
# select_obj.select_by_value('for')
# time.sleep(2)
#
# ## select_by_visible_text
# select_obj.select_by_visible_text('Land Rover')
# time.sleep(2)
# select_obj.select_by_visible_text('Nissan')
# time.sleep(2)
# select_obj.select_by_visible_text('Toyota')
# time.sleep(2)

##############################################################################################################
## Non standard list boxes

# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(options=opts)
#
# driver.get("https://www.irctc.co.in/nget/train-search")
# time.sleep(3)
#
# driver.find_element('xpath','(//div[@role="button"])[1]').click()
# time.sleep(2)
#
# driver.find_element('xpath','//span[text()="AC 2 Tier (2A)"]').click()
# time.sleep(2)
#
# driver.find_element('xpath','(//div[@role="button"])[2]').click()
# time.sleep(2)
#
# driver.find_element('xpath','//span[text()="LADIES"]').click()
# time.sleep(2)

#########################################################################################


from selenium import webdriver
from selenium.webdriver.support.select import Select

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=opts)

driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\demo.html')
time.sleep(2)

listbox = driver.find_element('xpath','//select[@id="standard_cars"]')
select_obj = Select(listbox)

all_cars = driver.find_element('xpath','//select[@id="standard_cars"]/option')
print(all_cars)          ## list of web-elements  ##[wb1,wb2,wb3,...wb12]

## select_by_index
# for i in range(0, len(all_cars)):
#     select_obj.select_by_index(i)
#     time.sleep(0.5)

# ## select_by_value
# for car in all_cars:
#     value = car.get_attribute('value')
#     select_obj.select_by_value(value)
#     time.sleep(1)

## select_by_visible_text
for car in all_cars:
    ele_text = car.text
    select_obj.select_by_visible_text(ele_text)
    time.sleep(0.5)






