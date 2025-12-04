from selenium.webdriver.common.by import By
from webdriver_manager.core import driver

from utility.Waitutility import WaitUtility
from utility.page_utility import Pageutility


class Admintile:
    def __init__(self, driver):
        self.driver = driver
        self.pageutility = Pageutility()
        self.waitutility = WaitUtility()
    def admindashboard(self):
        dashboardadmin = self.driver.find_element(By.XPATH, "//a[@class='small-box-footer']")
        self.waitutility.wait_until_clickable(driver, dashboardadmin)
        self.pageutility.click_on_element(dashboardadmin)
    def breadcrumb(self):
        menulink = self.driver.find_element(By.XPATH, "//a[text()='Home']")
        self.waitutility.wait_until_clickable(driver, menulink)
        self.pageutility.click_on_element(menulink)
    def verifyadmintilesearch(self):
        tilesearch = self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-primary']")
        self.waitutility.wait_until_clickable(driver, tilesearch)
        self.pageutility.click_on_element(tilesearch)
    def searchadminusername(self):
        usernameadminsearch = self.driver.find_element(By.XPATH, "//input[@id='un']").send_keys("sandeep")
        self.waitutility.wait_until_clickable(driver, usernameadminsearch)
        self.pageutility.click_on_element(usernameadminsearch)
    def selectusertype(self):
        usertype = self.driver.find_element(By.XPATH, "//select[@id='ut']")
        self.waitutility.wait_until_clickable(driver, usertype)
        self.pageutility.click_on_element(usertype)
    def clicksearchbutton(self):
        buttonsearch = self.driver.find_element(By.XPATH, "//button[@class='btn btn-block-sm btn-danger']")
        self.waitutility.wait_until_clickable(driver, buttonsearch)
        self.pageutility.click_on_element(buttonsearch)
    def searchadminusersreset(self):
        resetusers = self.driver.find_element(By.XPATH, "//a[@class='btn btn-default btn-fix']")
        self.waitutility.wait_until_clickable(driver, resetusers)
        self.pageutility.click_on_element(resetusers)


def admintile():
    return None