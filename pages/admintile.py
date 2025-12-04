from selenium.webdriver.common.by import By


class Admintile:
    def __init__(self, driver):
        self.driver = driver
    def admindashboard(self):
        self.driver.find_element(By.XPATH, "//a[@class='small-box-footer']").click()
    def breadcrumb(self):
        self.driver.find_element(By.XPATH, "//a[text()='Home']").click()
    def verifyadmintilesearch(self):
        self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-primary']").click()
    def searchadminusername(self):
        self.driver.find_element(By.XPATH, "//input[@id='un']").send_keys("sandeep")
    def selectusertype(self):
        self.driver.find_element(By.XPATH, "//select[@id='ut']").click()
    def clicksearchbutton(self):
        self.driver.find_element(By.XPATH, "//button[@class='btn btn-block-sm btn-danger']").click()
    def searchadminusersreset(self):
        self.driver.find_element(By.XPATH, "//a[@class='btn btn-default btn-fix']").click()


def admintile():
    return None