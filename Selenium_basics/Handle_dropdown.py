from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from Selenium_basics.basics import Basics


class Handle_dropdown(Basics):
    def verify_dropdown(self):
        self.driver.get("https://www.webdriveruniversity.com/Dropdown-Checkboxes-RadioButtons/index.html")
        dropdown = self.driver.find_element(By.XPATH,"//select[@id='dropdowm-menu-1']")
        select = Select(dropdown)
        select.select_by_index(1)
        select.select_by_value("python")
        select.select_by_visible_text("SQL")
    def verify_checkbox(self):
        self.driver.get("https://www.webdriveruniversity.com/Dropdown-Checkboxes-RadioButtons/index.html")
        checkbox = self.driver.find_element(By.XPATH,"//input[@value='option-1']")
        print(checkbox.is_selected())
        checkbox.click()
        print(checkbox.is_selected())
    def verify_radiobutton(self):
        self.driver.get("https://www.webdriveruniversity.com/Dropdown-Checkboxes-RadioButtons/index.html")
        self.driver.find_element(By.XPATH,"//input[@value='purple']").click()

handle_dropdown = Handle_dropdown()
handle_dropdown.initialize_browser()
handle_dropdown.verify_dropdown()
handle_dropdown.verify_checkbox()
handle_dropdown.verify_radiobutton()

