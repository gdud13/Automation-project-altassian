import pytest
import json
from selenium import webdriver

@pytest.fixture(scope="session")
def load_data():
    with open("data/users.json") as f:
        data = json.load(f)
    return data

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
