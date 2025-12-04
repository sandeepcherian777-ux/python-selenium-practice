import pytest
from selenium.webdriver.common.by import By

from pages.Loginpage import Loginpage
from pages.admintile import Admintile
from pages.news import News
from utility.Excelutility import Excelutility


class Testmanagenews:
    @pytest.mark.run(order=1)
    def test_verifymanagenews(self,browserinitialization):
        self.driver = browserinitialization
        excelutility = Excelutility()
        usernamevalue = excelutility.readUserData(2, 1)
        passwordvalue = excelutility.readUserData(2, 2)
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")
        loginpage = Loginpage(self.driver)
        loginpage.enter_username(usernamevalue)
        loginpage.enter_password(passwordvalue)
        loginpage.click_button()
        #self.driver.find_element(By.XPATH, "//input[@name='username']").send_keys(usernamevalue)
        #self.driver.find_element(By.XPATH, "//input[@name='password']").send_keys(passwordvalue)
        #self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        managenewses = News(self.driver)
        managenewses.managenews()
        #self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']").click()
        managenewses.addnews()
        #self.driver.find_element(By.XPATH,"//a[@class='btn btn-rounded btn-danger']").click()
        managenewses.enternewses()
        #self.driver.find_element(By.XPATH,"//textarea[@id='news']").send_keys("Enter news")
        managenewses.savenews()
        #self.driver.find_element(By.XPATH,"//button[@type='submit']").click()

    @pytest.mark.run(order=2)
    def test_verifysearch(self,browserinitialization):

        self.driver = browserinitialization
        excelutility = Excelutility()
        usernamevalue = excelutility.readUserData(2, 1)
        passwordvalue = excelutility.readUserData(2, 2)
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")
        loginpage = Loginpage(self.driver)
        loginpage.enter_username(usernamevalue)
        loginpage.enter_password(passwordvalue)
        loginpage.click_button()
        #self.driver.find_element(By.XPATH, "//input[@name='username']").send_keys(usernamevalue)
        #self.driver.find_element(By.XPATH, "//input[@name='password']").send_keys(passwordvalue)
        #self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        managenewse = News(self.driver)
        managenewse.managenews()
        #self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']").click()
        managenewse.verifysearch1()
        #self.driver.find_element(By.XPATH, "//a[@class ='btn btn-rounded btn-primary' and @onclick ='click_button(2)']").click()
        managenewse.enternewses()
        #self.driver.find_element(By.XPATH,"//input[@name='un']").send_keys("Enter news")
        managenewse.addnews()
        #self.driver.find_element(By.XPATH,"//button[@class='btn btn-danger btn-fix']").click()

    @pytest.mark.run(order=3)
    def test_verifyresetbutton(self,browserinitialization):
        self.driver = browserinitialization
        excelutility = Excelutility()
        usernamevalue = excelutility.readUserData(2, 1)
        passwordvalue = excelutility.readUserData(2, 2)
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")
        loginpage = Loginpage(self.driver)
        loginpage.enter_username(usernamevalue)
        loginpage.enter_password(passwordvalue)
        loginpage.click_button()
        #self.driver.find_element(By.XPATH, "//input[@name='username']").send_keys(usernamevalue)
        #self.driver.find_element(By.XPATH, "//input[@name='password']").send_keys(passwordvalue)
        #self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        newspage = News(self.driver)
        newspage.managenews()
        #self.driver.find_element(By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']").click()
        newspage.resetclick()
        #self.driver.find_element(By.XPATH,"//a[@class='btn btn-rounded btn-warning']").click()









