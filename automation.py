import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def run_automation(email, password, location):
    """
    Automates the process of logging into Unstop, searching for internships,
    and scraping the results.

    Args:
        email (str): The user's email for login.
        password (str): The user's password for login.
        location (str): The desired location for internships (e.g., 'Remote', 'Mumbai').
    """
    print("Starting internship search...")

    driver = None
    try:
        # Check if email, password, or location are empty
        if not email or not password or not location:
            return {"status": "error", "message": "Email, password, or location is not provided."}

        print("Initializing Chrome WebDriver...")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.maximize_window()

        # Open the login page
        print("Navigating to Unstop login page...")
        driver.get("https://unstop.com/auth/login")

        # Wait for the login form to load
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
        )
        print("Login form is ready.")

        # Find and fill the email and password fields
        email_field = driver.find_element(By.CSS_SELECTOR, "input[type='email']")
        password_field = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        email_field.send_keys(email)
        password_field.send_keys(password)
        
        # Click the login button
        print("Credentials entered. Attempting to log in...")
        login_button.click()
        
        # Wait for the URL to change, indicating a successful login
        WebDriverWait(driver, 20).until(EC.url_to_be("https://unstop.com/"))
        print("Login successful! Navigating to internships page.")
        
        # Navigate to the internships page
        driver.get("https://unstop.com/internship-portal")
        
        # Wait for the location filter to be visible and click it
        print("On internships page. Waiting for location filter to load...")
        try:
            location_filter = WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Location')]"))
            )
            location_filter.click()
            print("Location filter clicked.")
        except Exception:
            print("Location filter not found or clickable. Proceeding without filter.")

        # Select the desired location
        try:
            print(f"Selecting '{location}' location...")
            location_option = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, f"//label[contains(text(), '{location}')]"))
            )
            location_option.click()
            print(f"'{location}' filter applied.")
        except Exception:
            print(f"Could not find or click the '{location}' filter. Proceeding with default filters.")

        # Wait for internship cards to load after applying filters
        print("Waiting for internship cards to load...")
        WebDriverWait(driver, 20).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".opportunity-card_content__hP00k"))
        )
        
        internship_cards = driver.find_elements(By.CSS_SELECTOR, ".opportunity-card_content__hP00k")
        
        # Scrape data from the visible cards
        internships = []
        if not internship_cards:
            print("No internship cards found after applying filters.")
        else:
            for card in internship_cards:
                try:
                    title_element = card.find_element(By.CSS_SELECTOR, ".opportunity-card_title__C7b40")
                    company_element = card.find_element(By.CSS_SELECTOR, ".opportunity-card_companyName__U2p2M")
                    location_element = card.find_element(By.CSS_SELECTOR, ".opportunity-card_location__L67tC")

                    internship = {
                        "title": title_element.text.strip() if title_element else "N/A",
                        "company": company_element.text.strip() if company_element else "N/A",
                        "location": location_element.text.strip() if location_element else "N/A"
                    }
                    internships.append(internship)
                except Exception as e:
                    print(f"Error scraping a single internship card: {e}")
                    continue

        print(f"Scraped {len(internships)} internships.")
        
        return {"status": "success", "data": internships}

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return {"status": "error", "message": str(e)}

    finally:
        # Quit the driver
        if driver:
            driver.quit()
        print("Search complete.")
