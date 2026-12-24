from selenium import webdriver
from selenium.webdriver.common.by import By
from login_page import LoginPage
from secure_page import SecurePage
import pytest


@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    yield driver


def test_1():
    driver = webdriver.Chrome()

    driver.get("https://the-internet.herokuapp.com/login")

    user_name_text = driver.find_element(By.ID, "username")
    pasword_element = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.CSS_SELECTOR, "#login button")

    user_name_text.send_keys("tomsmith")
    pasword_element.send_keys("SuperSecretPassword!")
    login_button.click()

    secure_page_header = driver.find_element(By.CSS_SELECTOR, "#content h2")

    assert secure_page_header.text == "Secure Area"

    driver.quit()


def test_with_page_object(driver):
    login_page = LoginPage(driver)
    login_page.login_with("tomsmith", "SuperSecretPassword!")
    secure_page = SecurePage(driver)

    assert secure_page.get_title() == "Secure Area"

    driver.quit()