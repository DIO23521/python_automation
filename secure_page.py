from selenium.webdriver.common.by import By

class SecurePage:
    def __init__(self, driver):
        self.driver = driver
        self.title = (By.CSS_SELECTOR, "#content h2")

    def get_title(self):
        return self.driver.find_element(*self.title).text