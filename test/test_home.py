import pytest
from selenium.webdriver.common.by import By

from pages.Homepage import Homepage
from pages.Loginpage import Loginpage
from utility.Excelutility import Excelutility


class Testhome:
    #@pytest.mark.timeout(3)
    @pytest.mark.smoke

    def test_logout(self,crossBrowser):


        self.driver = crossBrowser
        excelutility = Excelutility()
        usernamevalue = excelutility.readUserData(2, 1)
        passwordvalue = excelutility.readUserData(2, 2)
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")
        loginpage = Loginpage(self.driver)
        loginpage.enter_username(usernamevalue)
        loginpage.enter_password(passwordvalue)
        loginpage.click_button()
        homepage = Homepage(self.driver)
        homepage.adminiconclick()
        homepage.admindropdown()
        #self.driver.find_element(By.XPATH,"//img[@class='img-circle']" ).click()
        #self.driver.find_element(By.XPATH,"//i[@class='ace-icon fa fa-power-off']").click()
        current_url=self.driver.current_url
        assert current_url=='https://groceryapp.uniqassosiates.com/admin/login'



