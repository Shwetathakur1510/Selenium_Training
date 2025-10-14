import time
import pytest

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

# driver= webdriver.Chrome(opts)
# wait_obj = WebDriverWait(driver, 10)
#
# driver.get("https://www.saucedemo.com/")
# time.sleep(2)
#
# @pytest.mark.dependency()                   ## Independent testcase--nothing in parenthesis(no parameter)
# def test_login():
#     driver.find_element('id','user-name').send_keys('standard_user')
#     time.sleep(2)
#     driver.find_element('id','password').send_keys('secret_sauce')
#     time.sleep(2)
#     driver.find_element('id','login-button').click()
#     time.sleep(2)
#     wait_obj.until(expected_conditions.url_contains('inventory'))
#
#
# @pytest.mark.dependency(depends=["test_login"])   ## Dependent testcase--> list of independent test case in parenthesis
# def test_logout():
#     driver.find_element('xpath','//button[@id="react-burger-menu-btn"]').click()
#     time.sleep(2)
#     driver.find_element('xpath','//a[text()="Logout"]').click()

####################################################################################################################################

@pytest.fixture(scope="module")
def setup():
    driver= webdriver.Chrome(opts)
    driver.get("https://www.saucedemo.com/")
    time.sleep(2)
    yield driver

@pytest.mark.dependency()                   ## Independent testcase--nothing in parenthesis(no parameter)
def test_login(setup):
    driver = setup
    wait_obj = WebDriverWait(driver, 10)
    driver.find_element('id','user-name').send_keys('standard_user')
    time.sleep(2)
    driver.find_element('id','password').send_keys('secret_sauce')
    time.sleep(2)
    driver.find_element('id','login-button').click()
    time.sleep(5)
    wait_obj.until(expected_conditions.url_contains('inventory'))


@pytest.mark.dependency(depends=["test_login"])   ## Dependent testcase--> list of independent test case in parenthesis
def test_logout(setup):
    driver = setup
    driver.find_element('xpath','//button[@id="react-burger-menu-btn"]').click()
    time.sleep(2)
    driver.find_element('xpath','//a[text()="Logout"]').click()



###############################################################################################################################################

# @pytest.mark.dependency()
# def test_login():
#     print("test login")
#
# @pytest.mark.dependency(depends=["test_login"])
# def test_logout():
#     print("test logout")

###############################################################################################################################

# @pytest.mark.dependency()
# def test_login():
#     raise Exception
#
#
# @pytest.mark.dependency(depends=["test_login"])
# def test_logout():
#     print("test logout")

######################################################################################################################################

# @pytest.mark.dependency()
# def test_login():
#     print("test login")
#
# @pytest.mark.dependency()
# def test_signup():
#     print("test signup")
#
# @pytest.mark.dependency(depends=["test_login","test_signup"])
# def test_logout():
#     print("test logout")

#####################################################################################################################################

# @pytest.mark.dependency()
# def test_login():
#     print("test login")
#
# @pytest.mark.dependency()
# def test_signup():
#     raise Exception
#
# @pytest.mark.dependency(depends=["test_login","test_signup"])
# def test_logout():
#     print("test logout")

####################################################################################################################################

# @pytest.mark.dependency()
# def test_login():
#     print("test login")
#
# @pytest.mark.dependency(depends=["test_login"])
# def test_signup():
#     print("test signup")
#
# @pytest.mark.dependency(depends=["test_signup"])
# def test_logout():
#     print("test logout")

###################################################################################################################################3
#
# @pytest.mark.dependency()
# def test_login():
#     raise Exception
#
# @pytest.mark.dependency(depends=["test_login"])
# def test_signup():
#     print("test signup")
#
# @pytest.mark.dependency(depends=["test_signup"])
# def test_logout():
#     print("test logout")

###########################################################################################################

# class TestSample:
#
#     @pytest.mark.dependency()
#     def test_login(self):
#         print("login executing")
#
#     @pytest.mark.dependency(depends=["test_login"])
#     def test_logout(self):
#         print("logout executing")

###########################################################################################

# class TestSample:
#
#     @pytest.mark.dependency()
#     def test_login(self):
#         print("login executing")
#
#     @pytest.mark.dependency(depends=["TestSample::test_login"])
#     def test_logout(self):
#         print("logout executing")

######################################################################################################################







































