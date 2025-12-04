from selenium.webdriver.common.by import By


class Homepage:
    def __init__(self, driver):
        self.driver=driver
    def adminiconclick(self):
        self.driver.find_element(By.XPATH, "//img[@class='img-circle']").click()
    def admindropdown(self):
        self.driver.find_element(By.XPATH, "//i[@class='ace-icon fa fa-power-off']").click()
