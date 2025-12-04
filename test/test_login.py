import pytest
from selenium.webdriver.common.by import By

from Constant import constants
from pages.Loginpage import Loginpage
from utility.Excelutility import Excelutility


class Testlogin:
    def test_verifyloginwithvalidcredentials(self,browserinitialization):
        self.driver = browserinitialization
        excelutility = Excelutility()
        usernamevalue = excelutility.readUserData(2,1)
        passwordvalue = excelutility.readUserData(2,2)
        self.driver.get(constants.url)
        loginpage = Loginpage(self.driver)
        loginpage.enter_username(usernamevalue)
        loginpage.enter_password(passwordvalue)
        loginpage.click_button()
        result = self.driver.current_url
        assert result == "https://groceryapp.uniqassosiates.com/admin"
    def test_verifyloginwithinvalidusername(self,browserinitialization):
        self.driver = browserinitialization
        excelutility = Excelutility()
        usernamevalue = excelutility.readUserData(4, 1)
        passwordvalue = excelutility.readUserData(4, 2)
        self.driver.get(constants.url)
        loginpage = Loginpage(self.driver)
        loginpage.enter_username(usernamevalue)
        loginpage.enter_password(passwordvalue)
        loginpage.click_button()
        result = self.driver.current_url
        assert result == "https://groceryapp.uniqassosiates.com/admin/login"
    def test_verifyloginwithinvalidpassword(self,browserinitialization):
        self.driver = browserinitialization
        excelutility = Excelutility()
        usernamevalue = excelutility.readUserData(3, 1)
        passwordvalue = excelutility.readUserData(3, 2)
        self.driver.get(constants.url)
        loginpage = Loginpage(self.driver)
        loginpage.enter_username(usernamevalue)
        loginpage.enter_password(passwordvalue)
        loginpage.click_button()
        result = self.driver.current_url
        assert result == "https://groceryapp.uniqassosiates.com/admin/login"
    @pytest.mark.parametrize("credentials",["user","userpass"])
    def test_verifyloginwithinvalidcredentials(self,browserinitialization,credentials):
        self.driver = browserinitialization
        excelutility = Excelutility()
        usernamevalue = excelutility.readUserData(5, 1)
        passwordvalue = excelutility.readUserData(5, 2)
        self.driver.get(constants.url)
        loginpage = Loginpage(self.driver)
        loginpage.enter_username(credentials)
        loginpage.enter_password(passwordvalue)
        loginpage.click_button()
        result = self.driver.current_url
        assert result == "https://groceryapp.uniqassosiates.com/admin/login"






