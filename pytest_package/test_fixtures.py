# def outer(func):
#     def wrapper(*args, **kwargs):
#         print("Good Morning")
#         func(*args, **kwargs)
#     return wrapper
#
# @outer
# def login():
#     print("login executing")
#
# login()

########################################################################################

import pytest

# @pytest.fixture
# def greet():               ## greet is fixture function
#      print("Good Morning")
#
# def test_login(greet):
#     print("Login executing")
#
# def test_signup():
#     print("Signup executing")
#
# def test_logout(greet):
#     print("Logout executing")

#####################################################################################

# @pytest.fixture              ## inbuilt decorator which is performing operations like setup and teardown
# def greet():                 ## greet is fixture function
#      print("Good Morning")   ## setup
#      yield
#      print("Good Evening")   ## teardown
#
# def test_login(greet):
#     print("Login executing")
#
# def test_signup(greet):
#     print("Signup executing")
#
# def test_logout(greet):
#     print("Logout executing")


'''
NOTE:- The operations before yield will execute before the execution of the test function
       The operations after yield will execute after the execution of the test function

'''
########################################################################################################

# @pytest.fixture(autouse=True)
# def greet():                 ## greet is fixture function
#      print("Good Morning")   ## setup
#      yield
#      print("Good Evening")   ## teardown
#
# def test_login():
#     print("Login executing")
#
# def test_signup():
#     print("Signup executing")
#
# def test_logout():
#     print("Logout executing")
############################################################################################

# @pytest.fixture(autouse=True)
# def greet():
#      print("Good Morning")   ## setup
#      yield
#      print("Good Evening")   ## teardown
#
# class TestSample:
#
#     # def test_login(self,greet):
#     #     print("Login executing")
#     #
#     # def test_signup(self,greet):
#     #     print("Signup executing")
#     #
#     # def test_logout(self,greet):
#     #     print("Logout executing")
#
#     def test_login(self):
#         print("Login executing")
#
#     def test_signup(self):
#         print("Signup executing")
#
#     def test_logout(self):
#         print("Logout executing")
#
#
# class TestExample:
#
#         def test_reg(self):
#             print("Reg executing")
#
#         def test_logout(self):
#             print("Logout executing")

###############################################################################################
#
# @pytest.fixture(scope='class', autouse=True)
# def greet():
#      print("Good Morning")    ## setup
#      yield
#      print("Good Evening")    ## teardown
#
# class TestSample:
#
#     def test_login(self,greet):
#         print("Login executing")
#
#     def test_signup(self,greet):
#         print("Signup executing")
#
#     def test_logout(self,greet):
#         print("Logout executing")
#
#     def test_reg(self,greet):
#         print("Reg executing")
#
#
# class Test_Example:
#     def test_wishlist(self):
#         print("Wishlist executing")
#
#     def test_order(self):
#         print("Order executing")

############################################################################################################
## apply fixture once


# @pytest.fixture(scope='module',autouse=True)
# def greet():
#      print("Good Morning")    ## setup
#      yield
#      print("Good Evening")    ## teardown
#
# def test_signup(self):
#     print("Signup executing")
#
# def test_reg(self):
#     print("Reg executing")
#
# class TestSample:
#
#     def test_login(self):
#         print("Login executing")
#
#     def test_wishlist(self):
#         print("wishlist executing")
#
#
# class Test_Example:
#     def test_order(self):
#         print("order executing")
#
#     def test_logout(self):
#         print("logout executing")
#
#############################################################################################


import time

from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

@pytest.fixture(scope='class')
def launching_browser():
    driver = webdriver.Chrome(opts)
    driver.implicitly_wait(10)
    driver.get("https://demowebshop.tricentis.com/")
    time.sleep(2)
    yield driver
    driver.close()



class TestRegister:

    def test_reg_link(self,launching_browser):
        launching_browser.find_element('xpath','//a[text()="Register"]').click()
        time.sleep(2)

    def test_gender_btn(self,launching_browser):
        launching_browser.find_element('id','gender-male').click()

    def test_fname(self,launching_browser):
        launching_browser.find_element('id','FirstName').send_keys('John')

    def test_lname(self,launching_browser):
        launching_browser.find_element('id','LastName').send_keys('Doe')

    def test_reg_email(self,launching_browser):
        launching_browser.find_element('id','Email').send_keys('john@gmail.com')

    def test_reg_pwd(self,launching_browser):
        launching_browser.find_element('id','Password').send_keys('john@123')

    def test_confirm_pwd(self,launching_browser):
        launching_browser.find_element('id','ConfirmPassword').send_keys('john@123')
        time.sleep(2)


class TestLogin:
    def test_login_link(self,launching_browser):
        launching_browser.find_element('xpath','//a[text()="Log in"]').click()
        time.sleep(2)

    def test_login_email(self,launching_browser):
        launching_browser.find_element('id','Email').send_keys('john@gmail.com')

    def test_login_pwd(self,launching_browser):
        launching_browser.find_element('id','Password').send_keys('john@123')


















