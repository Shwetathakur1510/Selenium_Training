import time

class TestLogin:
    def test_login_link(self,launching_browser):
        launching_browser.find_element('xpath','//a[text()="Log in"]').click()
        time.sleep(2)

    def test_login_email(self,launching_browser):
        launching_browser.find_element('id','Email').send_keys('john@gmail.com')

    def test_login_pwd(self,launching_browser):
        launching_browser.find_element('id','Password').send_keys('john@123')

