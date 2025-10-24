import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
  driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
  yield driver
  driver.quit()

#probando tests
def test_login(driver):
  driver.get("https://www.saucedemo.com/")

  driver.find_element(By.ID, "user-name").send_keys("standard_user")
  driver.find_element(By.ID, "password").send_keys("secret_sauce")
  driver.find_element(By.ID, "login-button").click()
  assert "/inventory.html" in driver.current_url, "No se loguea"


def test_titulo_saucedemo(driver):
  driver.get("https://www.saucedemo.com/")
  assert driver.title == "Swag Labs"
  print("Título:", driver.title)

