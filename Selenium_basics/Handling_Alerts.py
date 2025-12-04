from selenium.webdriver.common.by import By

from Selenium_basics.basics import Basics


class Handling_alerts(Basics):
    def verify_alerts(self):
        self.driver.get("https://demoqa.com/alerts")
        self.driver.find_element(By.XPATH,"//button[@id='alertButton']").click()
        alert = self.driver.switch_to.alert
        print(alert.text)
        alert.accept()
    def verify_confirmalert(self):
        self.driver.get("https://demoqa.com/alerts")
        self.driver.find_element(By.XPATH, "//button[@id='confirmButton']").click()
        alert = self.driver.switch_to.alert
        #alert.accept()
        alert.dismiss()
    def verify_promptalert(self):
        self.driver.get("https://demoqa.com/alerts")
        self.driver.find_element(By.XPATH, "//button[@id='promtButton']").click()
        alert = self.driver.switch_to.alert
        alert.send_keys("PLease proceed")
        alert.accept()

single_alert = Handling_alerts()
single_alert.initialize_browser()
#single_alert.verify_alerts()
single_alert.verify_confirmalert()
single_alert.verify_promptalert()


