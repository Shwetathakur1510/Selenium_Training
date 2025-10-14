import time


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