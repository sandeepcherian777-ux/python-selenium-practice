from Selenium_basics.basics import Basics


class Handle_browser_commands(Basics):
    def verify_commands(self):
        application_title = self.driver.title
        print(application_title)
        print(self.driver.current_url)
        print(self.driver.current_window_handle)
        print(self.driver.page_source)
browser_commands = Handle_browser_commands()
browser_commands.initialize_browser()
browser_commands.verify_commands()
