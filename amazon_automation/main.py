from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Chrome browser open
driver = webdriver.Chrome()

# Browser maximize
driver.maximize_window()

# Open Amazon
driver.get("https://www.amazon.in/")

# Wait setup
wait = WebDriverWait(driver, 20)

print("Amazon Opened")

# Search box
search = wait.until(
    EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
)

# Search product
search.send_keys("books")

search.send_keys(Keys.ENTER)

print("Books Searched")

time.sleep(5)

# Open first product
products = wait.until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h2 a"))
)

products[0].click()

print("First Product Opened")

# Switch new tab
tabs = driver.window_handles
driver.switch_to.window(tabs[1])

time.sleep(5)

# Add to cart
addcart = wait.until(
    EC.element_to_be_clickable((By.ID, "add-to-cart-button"))
)

addcart.click()

print("Product Added To Cart")

time.sleep(5)

# Go to cart
driver.get("https://www.amazon.in/gp/cart/view.html")

print("Cart Opened")

time.sleep(5)

# Proceed to checkout / payment page
proceed = wait.until(
    EC.element_to_be_clickable(
        (By.NAME, "proceedToRetailCheckout")
    )
)

proceed.click()

print("Payment Page Opened")

# Browser open rahega
input("Press Enter To Close Browser...")