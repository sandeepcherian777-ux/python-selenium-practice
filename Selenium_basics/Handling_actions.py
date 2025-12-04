import time

import pyautogui
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from Selenium_basics.basics import Basics


class Handling_Actions(Basics):
    def verify_rightclick(self):

        home = self.driver.find_element(By.XPATH,"//a[text()='Home']")
        actions = ActionChains(self.driver)
        actions.context_click(home).perform()
    def verify_mousehover(self):
        home = self.driver.find_element(By.XPATH, "//a[text()='Home']")
        actions = ActionChains(self.driver)
        actions.move_to_element(home).perform()
    def verify_draganddrop(self):
        self.driver.get("https://demoqa.com/droppable")
        dragable = self.driver.find_element(By.XPATH, "//div[@id='draggable']")
        dropme = self.driver.find_element(By.XPATH, "//div[@id='droppable']")
        actions = ActionChains(self.driver)
        actions.drag_and_drop(dragable, dropme).perform()

    def verify_keyboard_action(self):
        # Simulate pressing Ctrl + T to open a new tab (using pyautogui)
        pyautogui.hotkey('ctrl', 't')
        time.sleep(2)  # Adding delay for visibility
        pyautogui.write('https://www.google.com')  # Typing URL
        pyautogui.press('enter')  # Pressing Enter
action = Handling_Actions()
action.initialize_browser()
#action.verify_rightclick()
#action.verify_mousehover()
#action.verify_draganddrop()
action.verify_keyboard_action()

