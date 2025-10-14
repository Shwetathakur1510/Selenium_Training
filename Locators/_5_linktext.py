'''
text present b/w the anchor tag we call link text
to locate the web elements we use "link text" locator.
'''


import time
from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)

driver.get('https://www.kushals.com/?srsltid=AfmBOooHZLYBSPbX3MZcR3dR0DRrazKFKj48eiys0AIqVKvjoZg5wAtb')
time.sleep(5)


driver.find_element('link text','Occasions').click()
time.sleep(1)
driver.find_element('link text','Collection').click()
time.sleep(1)
driver.find_element('link text','Careers').click()
time.sleep(1)




