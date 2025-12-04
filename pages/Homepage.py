from selenium.webdriver.common.by import By
from webdriver_manager.core import driver

from utility.Waitutility import WaitUtility
from utility.page_utility import Pageutility


class Homepage:
    def __init__(self, driver):
        self.driver=driver
        self.pageutility = Pageutility()
        self.waitutility = WaitUtility()
    def adminiconclick(self):
        iconclick = self.driver.find_element(By.XPATH, "//img[@class='img-circle']")
        self.waitutility.wait_until_clickable(driver, iconclick)
        self.pageutility.click_on_element(iconclick)
    def admindropdown(self):
        dropdown = self.driver.find_element(By.XPATH, "//i[@class='ace-icon fa fa-power-off']")
        self.waitutility.wait_until_clickable(driver, dropdown)
        self.pageutility.click_on_element(dropdown)
