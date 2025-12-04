from Selenium_basics.basics import Basics


class Handle_navigation_commands(Basics):
    def verifying_navigation_commands(self):
        self.driver.get("https://www.amazon.ca/")
        self.driver.back()
        self.driver.forward()
        self.driver.refresh()
navigation_commands = Handle_navigation_commands()
navigation_commands.initialize_browser()
navigation_commands.verifying_navigation_commands()
