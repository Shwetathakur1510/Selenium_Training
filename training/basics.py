##-----------------------------------CHROME-----------------------------------------------------------
#---------Initialize chrome browser

#import time
#from selenium import webdriver
#c_driver=webdriver.Chrome()
#time.sleep(5)
## The above command automatically close the browser
##--------------------------------------------------------------------

#for preventing the browser to close automatically
# from selenium import webdriver
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# c_driver = webdriver.Chrome(opts)


#-------------------------------------FIREFOX-------------------------------------------------------
# no need to prevent it from automatically closing in firefox
##--------Initialize firefox browser

#from selenium import webdriver
#f_driver=webdriver.Firefox()


#--------------------------------------EDGE----------------------------------------------------------
##-------Initialize edge browser

#from selenium import webdriver
#import time
#e_driver=webdriver.Edge()
#time.sleep(10)

## The above command automatically close the browser
##--------------------------------------------------------------------
#for preventing the browser to close automatically

# from selenium import webdriver
# opts= webdriver.EdgeOptions()
# opts.add_experimental_option("detach",True)
# e_driver = webdriver.Edge(opts)
#

