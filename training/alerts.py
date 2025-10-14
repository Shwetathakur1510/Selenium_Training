import time

# ## Confirmation alert
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element('xpath','//button[text()="Confirmation Alert"]').click() ## we'll get a confirmation pop up
# time.sleep(2)
#
# alert_obj = driver.switch_to.alert
# alert_obj.accept()
# time.sleep(2)
#
# driver.find_element('xpath','//button[text()="Confirmation Alert"]').click() ## we'll get a confirmation pop up
# time.sleep(2)
# alert_obj.dismiss()
################################################################################################################


## Simple Alert

# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element('xpath','//button[text()="Simple Alert"]').click() ## we'll get a simple pop up
# time.sleep(2)
#
# alert_obj = driver.switch_to.alert
# alert_obj.accept()
# time.sleep(2)
#
# driver.find_element('xpath','//button[text()="Simple Alert"]').click()
# time.sleep(2)
#
# alert_obj.dismiss()


##################################################################################################

## Prompt Alert

# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element('xpath','//button[text()="Prompt Alert"]').click() ## we'll get a prompt pop up
# time.sleep(2)
#
# alert_obj = driver.switch_to.alert
#
# alert_obj.send_keys('Shweta')
# alert_obj.accept()

##########################################################################################################3

## Authentication pop up

# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get("https://the-internet.herokuapp.com/basic_auth")
# time.sleep(2)

## The above url will ask for username and password to launch application

##---------------------------------------------------------------------
## To handle such alerts we'll give the username and password in url only while launching application
## SYNTAX:- https://username:password@url

# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
# time.sleep(2)

############################################################################################

## File Upload

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver = webdriver.Chrome(opts)

driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(2)


## Single file

choose_file =  driver.find_element('xpath','//input[@id="singleFileInput"]')
file_path = r'C:\Users\hp\PycharmProjects\Selenium_Training\files\shweta.doc'
choose_file.send_keys(file_path)

## Multiple files

multiple_files =  driver.find_element('xpath','//input[@id="multipleFilesInput"]')
file1 = r'C:\Users\hp\PycharmProjects\Selenium_Training\files\file1.txt'
file2 = r'C:\Users\hp\PycharmProjects\Selenium_Training\files\file2.txt'
file3 = r'C:\Users\hp\PycharmProjects\Selenium_Training\files\file3.doc'

multiple_files.send_keys(f'{file1}\n{file2}\n{file3}')


#####################################################################################

# push notifications


# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# opts.add_argument('--disable-notifications')
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.irctc.co.in/nget/train-search')
# time.sleep(2)
#
# driver.find_element('xpath','//img[@id="disha-banner-close"]').click()
# time.sleep(1)
# driver.find_element('xpath','//button[text()="OK"]').click()