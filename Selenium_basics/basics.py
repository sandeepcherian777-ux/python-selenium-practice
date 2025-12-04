import time

from selenium import webdriver
class Basics:
    def __init__(self):
        self.driver = None
    def initialize_browser(self):
        #self.driver = webdriver.Chrome()
        self.driver = webdriver.Firefox()
        self.driver.get("https://selenium.qabible.in/")
        self.driver.maximize_window()
        time.sleep(5)
    def close_browser(self):
       # self.driver.close()
        self.driver.quit()
if __name__ == "__main__":
    base = Basics()
    base.initialize_browser()
    #base.close_browser()
