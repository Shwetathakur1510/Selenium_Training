''''
To group the testcases, we go for markers

'''

import pytest

# def test_login():
#     print('login executing')
#
# @pytest.mark.sanity
# def test_reg():
#     print('reg executing')
#
# @pytest.mark.sanity
# def test_signup():
#     print('signup executing')
#
# def test_logout():
#     print('logout executing')

####################################################################################

# @pytest.mark.sanity
# def test_login():
#     print('login executing')
#
# @pytest.mark.smoke
# def test_reg():
#     print('reg executing')
#
# @pytest.mark.regression
# def test_signup():
#     print('signup executing')
#
# @pytest.mark.sanity
# def test_logout():
#     print('logout executing')

#################################################################################

# @pytest.mark.smoke
# @pytest.mark.sanity
# def test_login():
#     print('login executing')
#
# @pytest.mark.regression
# @pytest.mark.smoke
# def test_reg():
#     print('reg executing')
#
#
# @pytest.mark.regression
# def test_signup():
#     print('signup executing')
#
# @pytest.mark.sanity
# @pytest.mark.smoke
# def test_logout():
#     print('logout executing')

####################################################################################################################

## Inbuilt markers
## skip

# import pytest
#
# def test_login():
#     print('login executing')
#
# @pytest.mark.skip(reason="reg already done")
# def test_reg():
#     print('reg executing')
#
# @pytest.mark.skip
# def test_signup():
#     print('signup executing')
#
# def test_logout():
#     print('logout executing')

############################################################################################

# import pytest
#
# @pytest.mark.skip
# class TestSample:
#     import pytest
#
#     def test_login(self):
#         print('login executing')
#
#     @pytest.mark.skip(reason="reg already done")
#     def test_reg(self):
#         print('reg executing')
#
#     @pytest.mark.skip
#     def test_signup(self):
#         print('signup executing')
#
#     def test_logout(self):
#         print('logout executing')

#########################################################################################################
'''
skipif:- skip the test cases but the skip is based on condition.
         it takes condition and reason as parameter
         both are mandatory parameters
         
SYNTAX:--  @pytest.mark.skipif(condition, reason)
           def test_case():
             pass
             
        if condition true = test case skipped
        if condition false = test case executed

'''
# import pytest
#
# @pytest.mark.skipif('p' in 'python', reason='condition is true')
# def test_login():
#     print('Testing login')
#######################################################################################

# import pytest

# @pytest.mark.skipif('l' in 'python', reason='condition is true')
# def test_login():
#     print('Testing login')

#######################################################################################################

# @pytest.mark.skip(True, reason="unnecessary test case")
# class TestSample:
#     import pytest
#
#     def test_login(self):
#         print('login executing')
#
#     @pytest.mark.skip(reason="reg already done")
#     def test_reg(self):
#         print('reg executing')

#################################################################################################

# @pytest.mark.skip(False, reason="unnecessary test case")
# class TestSample:
#     import pytest
#
#     def test_login(self):
#         print('login executing')
#
#     @pytest.mark.skip(reason="reg already done")
#     def test_reg(self):
#         print('reg executing')
#
###############################################################################################################

'''
xfail:- this is an expected failure
'''

# @pytest.mark.xfail
# def test_case1():
#     print('case 1 executing')
#
# def test_case2():
#     print('case 2 executing')
#
# def test_case3():
#     print('case 3 executing')
###############################################################

# @pytest.mark.xfail
# def test_case1():
#     raise Exception

################################################################################
# import time
#
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
#
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver= webdriver.Chrome(opts)
#
# wait_obj = WebDriverWait(driver, 10)
#
# driver.get("https://www.saucedemo.com/")
# time.sleep(2)
#
#
# @pytest.mark.xfail
# def test_login():
#     driver.find_element('id','user-name').send_keys('standard_userrrr')
#     time.sleep(2)
#     driver.find_element('id','password').send_keys('secret_sauce')
#     time.sleep(2)
#     driver.find_element('id','login-button').click()
#
#
#     wait_obj.until(expected_conditions.visibility_of_element_located(('xpath','//span[text()="Products"]')))
#     print("successful login")

########################################################################################################################

'''
parametrize:- 

'''
# import pytest
#
# @pytest.mark.parametrize("a,b", [(10,20)])
# def test_add(a,b):
#     print(a+b)
##################################################################

import pytest

@pytest.mark.parametrize("a,b", [(10,20),(-8,-9),(7,8),(30,50),(7,-7)])
def test_add(a,b):
    print(a+b)










































