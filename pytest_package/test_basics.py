# def login():
#     print("Login executing")
#
# def logout():
#     print("Logout executing")
#
# login()
# logout()

####################################################################################

# class Sample:
#     def login(self):
#         print("Login executing")
#
#     def logout(self):
#         print("Logout executing")
#
# s_obj = Sample()
# s_obj.login()
# s_obj.logout()

## To execute class, we should create the object and call the attributes

####################################################################################

'''
Pytest:- It is a unit testing framework
         Testing small portion of entire program is unit testing.
         
         To install pytest:
         pip install pytest
         
         RULES:-
         * filename should start with "test_"
         * filename should end with "_test.py"
            Eg:- test_filename.py OR filename_test.py
         * function names should start with "test_"
            Eg:- def test_funcname():
                   pass
         * class  name also should start with "Test"
            Eg:- class TestClassname":
                   pass     
                   
  When we follow the rules, pytest will automatically recognize the files, functions and
  classes which follows pytest rules.
  So, we can execute without calling test_functions or creating the object for TestClass
  
  To execute the test files
  Right click anywhere on test file --> open in --> terminal--> pytest test_filename.py -vs
    -v: verbosity -> this gives detailed explanation of the code
    -s: scripting -> this will print all the statements
      
'''

from logging import exception


# def test_login():
#     print("Login executing")
#
# def signup():                  ## not following pytest rules. it is not a test function
#     print("Signup executing")  ## pytest cannot recognize function which doesn't follow rules
#
# def test_logout():
#     print("Logout executing")

## test_basics.py::test_login      Login executing    PASSED
## test_basics.py::test_logout     Logout executing   PASSED

#########################################################################################3#################3

# def test_login():
#     print("login executing")
#     def test_signup():
#         print("signup executing")
#
# ## collected 1 item
# ## test_basics.py::test_login    login executing   PASSED
# ## In case of nested test_functions pytest can only execute outer test_functions
# ## Pytest cannot recognize the inner test_functions

###########################################################################################################

# def test_login():
#     raise Exception
# def test_signup():
#     print("signup executing")
# def test_logout():
#     print("logout executing")




##############################################################################################################3







########################################################################################################







############################################################################################################

# class TestSample:
#     def test_login(self):
#         print("login executing")
#     def test_logout(self):
#         print("logout executing")


#################################################################################################























































#########################################################################################
import time

from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

driver = webdriver.Chrome(opts)

driver.get("https://demowebshop.tricentis.com/")
time.sleep(2)


class TestRegister:

    def test_reg_link(self):
        driver.find_element('xpath','//a[text()="Register"]').click()
        time.sleep(2)

    def test_gender_btn(self):
        driver.find_element('id','gender-male').click()

    def test_fname(self):
        driver.find_element('id','FirstName').send_keys('John')

    def test_lname(self):
        driver.find_element('id','LastName').send_keys('Doe')

    def test_reg_email(self):
        driver.find_element('id','Email').send_keys('john@gmail.com')

    def test_reg_pwd(self):
        driver.find_element('id','Password').send_keys('john@123')

    def test_confirm_pwd(self):
        driver.find_element('id','ConfirmPassword').send_keys('john@123')
        time.sleep(2)


class TestLogin:
    def test_login_link(self):
        driver.find_element('xpath','//a[text()="Log in"]').click()
        time.sleep(2)

    def test_login_email(self):
        driver.find_element('id','Email').send_keys('john@gmail.com')

    def test_login_pwd(self):
        driver.find_element('id','Password').send_keys('john@123')















