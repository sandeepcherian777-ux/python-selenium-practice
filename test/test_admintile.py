from select import select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from pages.Loginpage import Loginpage
from pages.admintile import admintile, Admintile
from utility.Excelutility import Excelutility

class Testtile:
    def test_verifybreadcrumb(self,browserinitialization):
        self.driver = browserinitialization
        excelutility = Excelutility()
        usernamevalue = excelutility.readUserData(2, 1)
        passwordvalue = excelutility.readUserData(2, 2)
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")
        loginpage = Loginpage(self.driver)
        loginpage.enter_username(usernamevalue)
        loginpage.enter_password(passwordvalue)
        loginpage.click_button()
        tile = admintile(self.driver)
        tile.admindashboard()
        tile.breadcrumb()
        #self.driver.find_element(By.XPATH,"//a[@class='small-box-footer']").click()
        #self.driver.find_element(By.XPATH,"//a[text()='Home']").click()
        breadcrumb = self.driver.current_url
        assert breadcrumb =='https://groceryapp.uniqassosiates.com/admin/home'

    def test_verifyadmintile(self, browserinitialization):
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
        admintiles = Admintile(self.driver)

        admintiles.admindashboard()
        #self.driver.find_element(By.XPATH, "//a[@class='small-box-footer']").click()
        admintiles.verifyadmintilesearch()
        #self.driver.find_element(By.XPATH,"//a[@class='btn btn-rounded btn-primary']").click()
        admintiles.searchadminusername()
        #self.driver.find_element(By.XPATH,"//input[@id='un']").send_keys("sandeep")
        admintiles.selectusertype()
        #self.driver.find_element(By.XPATH,"//select[@id='ut']").click()
        dropdown = self.driver.find_element(By.XPATH,"//select[@id='ut']")
        select = Select(dropdown)
        select.select_by_visible_text("Staff")
        admintiles.clicksearchbutton()
        #self.driver.find_element(By.XPATH,"//button[@class='btn btn-block-sm btn-danger']").click()
        searchresult = self.driver.current_url
        assert searchresult == 'https://groceryapp.uniqassosiates.com/admin/user/index?un=sandeep&ut=staff&Search=sr'

    def test_verifyreset(self, browserinitialization):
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
        admintiles = Admintile(self.driver)

        admintiles.admindashboard()
        #self.driver.find_element(By.XPATH, "//a[@class='small-box-footer']").click()
        admintiles.verifyadmintilesearch()
        #self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-primary']").click()
        admintiles.searchadminusername()
        #self.driver.find_element(By.XPATH, "//input[@id='un']").send_keys("sandeep")
        admintiles.selectusertype()
        #self.driver.find_element(By.XPATH, "//select[@id='ut']").click()
        dropdown = self.driver.find_element(By.XPATH, "//select[@id='ut']")
        select = Select(dropdown)
        select.select_by_visible_text("Staff")
        reset = Admintile(self.driver)
        reset.searchadminusersreset()
        #self.driver.find_element(By.XPATH,"//a[@class='btn btn-default btn-fix']").click()
        reset = self.driver.current_url
        assert reset =='https://groceryapp.uniqassosiates.com/admin/list-admin'







