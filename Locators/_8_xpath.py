'''
xpath   :   To locate any web-element on the application uniquely, we go for xpath
            We can locate the elements using attributes, can locate elements using text,
            indexing is possible, can locate dynamically changing elements, backtraversing is possible.
            We can locate any element on the web-application using xpath

            There are 2 types of xpath
            *   absolute xpath  :   Starts from the root of html
                                    We use / to write the absolute xpath
                                    / represents immediate child

            *   relative xpath  :   Does not start from the root of html
                                    We use // to write the relative xpath
                                    // represents any child

                      SYNTAX---> using attribute name and attribute value
                                    //tagname[@attr_name='attr_value']

                      SYNTAX---> using text
                                   //tagname[text()="text"]

'''




# import time
# from selenium import webdriver
#
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver = webdriver.Chrome(opts)


# ## ABSOLUTE PATH
# driver.get('https://www.saucedemo.com/')
#
# driver.find_element('xpath', '/html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input').send_keys('standard_user')
# #html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input
# time.sleep(1)
# driver.find_element('xpath','/html/body/div/div/div[2]/div[1]/div/div/form/div[2]/input').send_keys('secret_sauce')
# time.sleep(1)
# driver.find_element('xpath','/html/body/div/div/div[2]/div[1]/div/div/form/input').click()




# RELATIVE XPATH

# SYNTAX---> using attribute name and attribute value
#           //tagname[@attr_name='attr_value']


# driver.get('https://www.saucedemo.com/')
#
# driver.find_element('xpath', '//input[@id="user-name"]').send_keys('standard_user')
# time.sleep(1)
# driver.find_element('xpath','//input[@id="password"]').send_keys('secret_sauce')
# time.sleep(1)
# driver.find_element('xpath','//input[@id="login-button"]').click()
# time.sleep(4)
# driver.find_element('xpath','//button[@id="react-burger-menu-btn"]').click()
# time.sleep(1)
# driver.find_element('xpath','//a[@id="logout_sidebar_link"]').click()
# time.sleep(1)


# SYNTAX---> using text
#            //tagname[text()="text"]

######################################################################################
# Eg1
# driver.get('https://www.flipkart.com/')
# time.sleep(3)
#
# driver.find_element('xpath','//span[text()="Mobiles & Tablets"]').click()
# time.sleep(1)
# driver.find_element('xpath','//a[text()="Flights"]').click()
# time.sleep(1)
# driver.find_element('xpath','//a[text()="Login"]').click()
# time.sleep(1)


######################################################################
# Eg2
# driver.get('https://www.amazon.in/')
#
# driver.find_element('xpath','//a[text()="MX Player"]').click()
# time.sleep(2)
# driver.find_element('xpath','//span[text()="Web Series"]').click()
# time.sleep(2)
# driver.find_element('xpath','//span[text()="Movies"]').click()
# time.sleep(2)
# driver.find_element('xpath','//span[text()="Home"]').click()


############################################################################################
# Eg3

# driver.get('https://www.swarovski.com/en-IN/')
# time.sleep(3)
#
# driver.find_element('xpath','//span[text()="Jewelry"]').click()
# time.sleep(4)
# driver.find_element('xpath','//span[text()="Watches"]').click()
# time.sleep(4)
# driver.find_element('xpath','//span[text()="Accessories"]').click()
#



## GROUP INDEXING   #####################################################################
# Eg1

# import time
# from selenium import webdriver
#
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver =  webdriver.Chrome(opts)
#
# driver.get('https://www.youtube.com/')
#
# driver.maximize_window()
#
# driver.find_element('xpath','//input[@name="search_query"]').send_keys('The Bengal Files')
# time.sleep(1)
# driver.find_element('xpath','//button[@title="Search"]').click()
# time.sleep(1)
# driver.find_element('xpath','(//yt-formatted-string[@class="style-scope ytd-video-renderer"])[5]').click()
# time.sleep(1)
#

###################################################################################################################
# Eg2

# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# driver.find_element('xpath', '(//input[@type="text"])[1]').send_keys('Sherlock')
# time.sleep(1)
# driver.find_element('xpath', '(//input[@type="text"])[2]').send_keys('Holmes')
# time.sleep(1)
# driver.find_element('xpath', '(//input[@id="sex"])[2]').click()
# time.sleep(2)
# driver.find_element('xpath', '(//input[@type="text"])[5]').send_keys('sherlock@gmail.com')
# time.sleep(2)
# driver.find_element('xpath','//input[@type="password"]').send_keys('5315')

###############################################################################################
# MIXED EXAMPLES
# ##Eg1

# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://store.steampowered.com/')
# time.sleep(2)
# driver.find_element('xpath', '//a[text()="login"]').click()
# time.sleep(2)
# driver.find_element('xpath', '(//input[@type="text"])[1]').send_keys('Krishna')
# time.sleep(2)
# time.sleep(1)
# driver.find_element('xpath', '//input[@type="password"]').send_keys('kk@123')
# time.sleep(1)
# driver.find_element('xpath', '//button[text()="Sign in"]').click()


###############################################################################################
##Eg4
#
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.primevideo.com/')
# time.sleep(2)
# driver.find_element('xpath', '//a[text()="Sign in to join Prime"]').click()
# time.sleep(2)
# driver.find_element('xpath', '//a[@id="createAccountSubmit"]').click()
# time.sleep(2)
# driver.find_element('xpath', '//input[@id="ap_customer_name"]').send_keys('Shweta')
# time.sleep(1)
# driver.find_element('xpath', '//input[@id="ap_phone_number"]').send_keys('9088787788')
# time.sleep(1)
# driver.find_element('xpath', '//input[@id="ap_password"]').send_keys('shw@12345')
# time.sleep(1)
# driver.find_element('xpath', '//input[@id="continue"]').click()
# time.sleep(1)

##########################################################################################################################

'''
contains:   locate the partial text of any tag name
           SYNTAX:-  //tagname[contains(text(), "partial_text")]
                     
'''

## Eg 1
# import time
# from selenium import webdriver
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver = webdriver.Chrome(opts)
#
# driver.get("https://www.giva.co/")
# driver.maximize_window()
#
# driver.find_element('xpath','//span[contains(text(),"Gold with Lab Diamonds")]').click()
# time.sleep(2)
# driver.find_element('xpath','//span[contains(text(),"GIVA Gift Card")]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[contains(text(),"CHECK BALANCE")]').click()
# time.sleep(2)

###################################################################################################

## Eg2
# import time
# from selenium import webdriver
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver = webdriver.Chrome(opts)
#
# driver.get("https://www.malabargoldanddiamonds.com/")
# time.sleep(2)
# driver.maximize_window()
#
# driver.find_element('xpath', '//a[contains(text(),"Uncut Diamond")]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[contains(text(),"Platinum")]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[contains(text(),"Gold Coins")]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[contains(text(),"Watches")]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[contains(text(),"Diamond")]').click()
# time.sleep(2)
####################################################################################################

# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\demo.html')
# driver.maximize_window()
# time.sleep(2)
#
# # driver.find_element('xpath','//td[text()="Ruby"]/..//input[@name="download"]').click()
# # time.sleep(2)
#
# driver.find_element('xpath','//td[text()="Windows"]/..//a[text()="Download"]').click()
# time.sleep(2)

#######################################################################################################################

# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get("https://www.python.org/")
# time.sleep(2)
#
# driver.find_element('xpath','//a[text()="Downloads"]').click()
# time.sleep(1)
# driver.find_element('xpath','//a[text()="Python 3.13.4"]/../..//a[text()="Release Notes"]').click()
# time.sleep(1)

##############################################################################################################################

# import time
# from selenium import webdriver
# driver= webdriver.Firefox()
#
# driver.get('https://www.iforex.in/tools/live-rates')
# time.sleep(5)
# bitcoin_sell = driver.find_element('xpath','(//div[text()="Bitcoin"]/../..//span)[2]')
# # print(bitcoin_sell)   # web element # giving some address
# print("selling price of bitcoin is {bitcoin_sell.text}")
# bitcoin_buy = driver.find_element('xpath','(//div[text()="Bitcoin"]/../..//span)[3]')
# print("buying price of bitcoin is {bitcoin_buy.text}")

####################################################################################################

# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get("https://www.tradingview.com/")
# time.sleep(4)
# driver.find_element('xpath','//span[text()="Search"]').click()
# time.sleep(2)
# driver.find_element('xpath','//input[@name="query"]').send_keys('Tatamotors')
# time.sleep(2)
# driver.find_element('xpath','(//button[@aria-label="Search"])[3]').click()
# time.sleep(1)
# tatamotors_share= driver.find_element('xpath','//span[text()="TATAMOTORS"]/../../..//span[@class="priceWrapper-qWcO4bp9"]')
# print(tatamotors_share.text)

################################################################################################################################







































































































##########################################################################################################
## Eg1

# driver.get("https://www.myntra.com/")
# time.sleep(3)
#
# driver.find_element('xpath', '//*[@id="desktop-header-cnt"]/div[2]/nav/div/div[1]/div/a').click()
# time.sleep(4)
# driver.find_element('xpath','//*[@id="desktop-header-cnt"]/div[2]/nav/div/div[4]/div/a').click()
# time.sleep(1)
# driver.find_element('xpath','//*[@id="desktop-header-cnt"]/div[2]/nav/div/div[2]/div/a').click()
# time.sleep(1)
# driver.find_element('xpath','//*[@id="desktop-header-cnt"]/div[2]/nav/div/div[3]/div/a').click()
# time.sleep(1)
# driver.find_element('xpath','//*[@id="desktop-header-cnt"]/div[2]/nav/div/div[5]/div/a').click()
# time.sleep(1)
#



############################################################################################3
## Eg2


# driver.get("https://testautomationpractice.blogspot.com/")
#
# driver.find_element('xpath','//*[@id="name"]').send_keys('Shweta')
# time.sleep(1)
# driver.find_element('xpath','//*[@id="email"]').send_keys('abc@123')
# time.sleep(1)
# driver.find_element('xpath','//*[@id="phone"]').send_keys('9999999999')
# time.sleep(1)
# driver.find_element('xpath','//*[@id="female"]').click()
# time.sleep(1)


