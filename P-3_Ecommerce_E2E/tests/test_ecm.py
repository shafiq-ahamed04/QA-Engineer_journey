from selenium.webdriver.common.by import By

def test_homepage(driver):
    driver.get("https://www.saucedemo.com/")
    assert "Swag Labs" in driver.title

def test_login(driver):
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")

    driver.find_element(By.ID, "login-button").click()

def test_add_to_cart(driver):
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()

    cart_badge = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge")

    assert cart_badge.text == "2"
    