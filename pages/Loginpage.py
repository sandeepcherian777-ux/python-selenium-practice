from selenium.webdriver.common.by import By
from webdriver_manager.core import driver

from utility.Waitutility import WaitUtility
from utility.page_utility import Pageutility


class Loginpage:
    def __init__(self, driver):
        self.driver = driver
        self.pageutility = Pageutility()
        self.waitutility = WaitUtility()
    def enter_username(self,usernamevalue):
        usernamefield = self.driver.find_element(By.XPATH, "//input[@name='username']")
        self.pageutility.send_data_to_element(usernamefield,usernamevalue)

    def enter_password(self, passwordvalue):
        passwordfield = self.driver.find_element(By.XPATH, "//input[@name='password']")
        self.pageutility.send_data_to_element(passwordfield,passwordvalue)

    def click_button(self):
       signin = self.driver.find_element(By.XPATH, "//button[@type='submit']")
       self.waitutility.wait_until_clickable(driver, signin)
       self.pageutility.click_on_element(signin)

