from selenium.webdriver.common.by import By
from webdriver_manager.core import driver


class News:
    def __init__(self, driver):
        self.driver = driver
    def managenews(self):
        newsmanage = self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']")
        self.waitutility.wait_until_clickable(driver, newsmanage)
        self.pageutility.click_on_element(newsmanage)
    def addnews(self):
        newsadd = self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-danger']")
        self.waitutility.wait_until_clickable(driver, newsadd)
        self.pageutility.click_on_element(newsadd)
    def enternewses(self):
        newsspace = self.driver.find_element(By.XPATH, "//input[@class ='form-control' and @name='un']")
        self.waitutility.wait_until_clickable(driver, newsspace)
        self.pageutility.send_data_to_element(newsspace,"Enter a news")
    def savenews(self):
        newssave = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        self.waitutility.wait_until_clickable(driver, newssave)
        self.pageutility.click_on_element(newssave)
    def resetclick(self):
        clickreset = self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-warning']")
        self.waitutility.wait_until_clickable(driver, clickreset)
        self.pageutility.click_on_element(clickreset)
    def verifysearch1(self):
        searchverify1 = self.driver.find_element(By.XPATH, "//a[@class ='btn btn-rounded btn-primary' and @onclick='click_button(2)']")
        self.waitutility.wait_until_clickable(driver, searchverify1)
        self.pageutility.click_on_element(searchverify1)
