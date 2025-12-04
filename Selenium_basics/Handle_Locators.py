from selenium.webdriver.common.by import By

from Selenium_basics.basics import Basics


class Handle_locators(Basics):
    def verify_locators(self):
        self.driver.get("https://selenium.qabible.in/simple-form-demo.php")
        self.driver.find_element(By.ID,"single-input-field")
        self.driver.find_element(By.CLASS_NAME,"form-control")
        self.driver.find_element(By.TAG_NAME,"input")
        self.driver.find_element(By.LINK_TEXT,"Simple Form Demo")
        self.driver.find.element(By.PARTIAL_LINK_TEXT,"Simple Form")
        self.driver.find_element(By.CSS_SELECTOR,"button[id='button-one']")
        self.driver.find_element(By.XPATH,"//button[@id='button-one']")

        # XPath access using parent
        self.driver.find_element(By.XPATH, "//div[contains(text(), 'Single Input Field')]//parent::div[@class='card']")

        # XPath access using child
        self.driver.find_element(By.XPATH, "//div[@class='card']//child::button[@id='button-one']")

        # XPath access using following
        self.driver.find_element(By.XPATH, "//button[@id='button-one']//following::div[@class='card']")

        # XPath access using preceding
        self.driver.find_element(By.XPATH, "//button[@id='button-one']//preceding::div[@class='card']")

        # XPath access using ancestor
        self.driver.find_element(By.XPATH, "//div/ancestor::div[@class='card']")

        # XPath access using descendant
        self.driver.find_element(By.XPATH, "//div[@class='card']//descendant::div")

