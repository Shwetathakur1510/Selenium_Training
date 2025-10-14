import time
from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)

# driver.get('https://demowebshop.tricentis.com/')
#
# #driver.find_element('partial link text', 'Books
# #        ').click()
#
# driver.find_element('partial link text', 'Book').click()
# time.sleep(1)
# driver.find_element('partial link text', 'Computers').click()
# time.sleep(1)
# driver.find_element('partial link text', 'Electronics').click()
# time.sleep(1)


######################################################################
## Eg2

driver.get('https://www.kushals.com/?srsltid=AfmBOooHZLYBSPbX3MZcR3dR0DRrazKFKj48eiys0AIqVKvjoZg5wAtb')
time.sleep(5)


driver.find_element('partial link text','Occasions').click()
time.sleep(1)
driver.find_element('partial link text','Collection').click()
time.sleep(1)
driver.find_element('partial link text','Careers').click()
time.sleep(1)
