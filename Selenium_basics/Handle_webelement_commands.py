from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from Selenium_basics.basics import Basics


class WebElement(Basics):
    def verify_commands(self):
        self.driver.get("https://selenium.qabible.in/simple-form-demo.php")
        textbox = self.driver.find_element(By.XPATH, "//input[@id='single-input-field']")
        textbox.send_keys("sandeep")
        button = self.driver.find_element(By.XPATH,"//button[@id='button-one']")
        button.click()
        print_message = self.driver.find_element(By.XPATH,"//div[@id='message-one']")
        print(print_message.text)
        print(button.is_displayed())
        print(button.is_enabled())
        textbox.clear()
webelement_commands = WebElement()
webelement_commands.initialize_browser()
webelement_commands.verify_commands()
