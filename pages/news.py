from selenium.webdriver.common.by import By


class News:
    def __init__(self, driver):
        self.driver = driver
    def managenews(self):
        self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']").click()
    def addnews(self):
        self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-danger']").click()
    def enternewses(self):
        self.driver.find_element(By.XPATH, "//input[@class ='form-control' and @name='un']").send_keys("Enter news")
    def savenews(self):
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
    def resetclick(self):
        self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-warning']").click()
    def verifysearch1(self):
        self.driver.find_element(By.XPATH, "//a[@class ='btn btn-rounded btn-primary' and @onclick='click_button(2)']").click()
