from selenium.webdriver.common.by import By

from Selenium_basics.basics import Basics


class Handle_Frames(Basics):
    def verify_Frames(self):
        self.driver.get("https://demoqa.com/frames")
        total_frames = self.driver.find_elements(By.TAG_NAME, "iframe")
        # Print the number of frames
        print(len(total_frames))
        frame_element=self.driver.find_element(By.XPATH,"//iframe[@id='frame1']")
        self.driver.switch_to.frame(frame_element)
        print(self.driver.find_element(By.ID, "sampleHeading").text)
        print(self.driver.find_element(By.ID, "sampleHeading").text)
        self.driver.switch_to.default_content()# it is using for removing focusing of text and set it to default

iframe = Handle_Frames()
iframe.initialize_browser()
iframe.verify_Frames()


