import time

import self
from pyautogui import click
from selenium.webdriver.common.by import By

from Selenium_basics.basics import Basics


class Handling_Multiplewindow(Basics):
    def verify_Handling_Multiplewindow(self):
        self.driver.get("https://demo.guru99.com/popup.php")
        first_window_handle_id = self.driver.current_window_handle
        print("First window handle ID:", first_window_handle_id)
        self.driver.find_element(By.XPATH,"//a[text()='Click Here']").click()
        handle_ids = self.driver.window_handles
        print("All window handles:", handle_ids)

        # Switch to the new window
        for handle in handle_ids:
            if handle != first_window_handle_id:
                # Switch to the new window
                self.driver.switch_to.window(handle)
                time.sleep(5)

                # Perform actions on the new window
                email_fld = self.driver.find_element(By.XPATH, "//input[@name='emailid']")
                email_fld.send_keys("abc@gmail.com")

                submit_fld = self.driver.find_element(By.XPATH, "//input[@name='btnLogin']")
                submit_fld.click()

                # Switch back to the main window
                self.driver.switch_to.window(first_window_handle_id)

                # Optional: Wait for a few seconds to observe results
                time.sleep(2)
multiple_window = Handling_Multiplewindow()
multiple_window.initialize_browser()
multiple_window.verify_Handling_Multiplewindow()


