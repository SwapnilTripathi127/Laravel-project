"""
Selenium Login Test Script
--------------------------
Opens the local Laravel login page, fills in a random email and password,
waits briefly so the values are visible, then closes the browser.

Requirements:
    pip install selenium webdriver-manager

Usage:
    python selenium_login_test.py
"""

import time
import random
import string
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

try:
    from webdriver_manager.chrome import ChromeDriverManager
    service = Service(ChromeDriverManager().install())
except Exception:
    # Fall back to Selenium Manager (Selenium 4.6+)
    service = None


def random_email():
    """Generate a random valid email address."""
    user = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    domains = ['gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com']
    return f"{user}@{random.choice(domains)}"


def random_password(length=12):
    """Generate a random password."""
    chars = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choices(chars, k=length))


def main():
    # Set up Chrome
    options = webdriver.ChromeOptions()
    if service:
        driver = webdriver.Chrome(service=service, options=options)
    else:
        driver = webdriver.Chrome(options=options)

    try:
        url = "http://127.0.0.1:8000"
        print(f"[1] Opening {url} ...")
        driver.get(url)

        # Wait for the login page to load (wait for the email input field)
        print("[2] Waiting for login page to load ...")
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "email"))
        )
        print("    Login page loaded successfully.")

        # Generate random credentials
        email = random_email()
        password = random_password()

        # Fill in the email field
        email_field = driver.find_element(By.ID, "email")
        email_field.clear()
        email_field.send_keys(email)
        print(f"[3] Entered email: {email}")

        # Fill in the password field
        password_field = driver.find_element(By.ID, "password")
        password_field.clear()
        password_field.send_keys(password)
        print(f"[4] Entered password: {password}")

        # Wait so values are visible
        print("[5] Waiting 3 seconds so values are visible ...")
        time.sleep(3)

        print("[6] Test completed successfully. Closing browser.")

    except Exception as e:
        print(f"[ERROR] {e}")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()
