from selenium.webdriver.common.by import By

from Selenium_basics.basics import Basics


class Handle_Tables(Basics):
    def verify_table_handling(self):
        self.driver.get("https://money.rediff.com/indices/nse")
        print(self.driver.find_element(By.XPATH,"//table[@id='dataTable']").text)
        print("third row is",self.driver.find_element(By.XPATH,"//table[@id='dataTable']/tbody/tr[3]").text)
        print("third row second column is", self.driver.find_element(By.XPATH, "//table[@id='dataTable']/tbody/tr[3]/td[2]").text)
        print("last row is",self.driver.find_element(By.XPATH, "//table[@id='dataTable']/tbody/tr[last()]").text)

table_handle = Handle_Tables()
table_handle.initialize_browser()
table_handle.verify_table_handling()
