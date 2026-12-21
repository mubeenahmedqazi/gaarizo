"""Gaarizo final-term Selenium tests (5 test cases).

Usage:  python test_final.py [base_url] [--headed]
        base_url defaults to APP_URL or http://localhost
"""
import json
import os
import sys
import unittest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

HEADED = "--headed" in sys.argv
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
BASE_URL = (ARGS[0] if ARGS else os.environ.get("APP_URL", "http://localhost")).rstrip("/")
SHOT_DIR = os.path.dirname(os.path.abspath(__file__))


class GaarizoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        opts = Options()
        if not HEADED:
            opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        opts.add_argument("--window-size=1366,900")
        cls.driver = webdriver.Chrome(options=opts)   # Selenium Manager downloads chromedriver
        cls.wait = WebDriverWait(cls.driver, 20)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def shot(self, name):
        self.driver.save_screenshot(os.path.join(SHOT_DIR, name + ".png"))

    def test_1_homepage_loads(self):
        """TC1: Home page loads and shows the site title."""
        self.driver.get(BASE_URL + "/")
        title = self.wait.until(EC.visibility_of_element_located((By.ID, "site-title")))
        self.assertIn("Gaarizo", title.text)
        self.assertTrue(self.driver.title.strip())
        self.shot("tc1_home")

    def test_2_api_response_through_frontend(self):
        """TC2: Frontend -> backend -> database: /api/health returns db connected."""
        self.driver.get(BASE_URL + "/api/health")
        data = json.loads(self.driver.find_element(By.TAG_NAME, "pre").text)   # Chrome shows JSON inside <pre>
        self.assertEqual(data["status"], "200")
        self.assertEqual(data["db"], "connected")
        print(f"\n    backend host: {data['hostname']}, db: {data['db']}")
        self.shot("tc2_api_health")

    def test_3_car_list_loaded_from_database(self):
        """TC3: /cars shows car cards that come from the database."""
        self.driver.get(BASE_URL + "/cars")
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#car-list .car-card")))
        cards = self.driver.find_elements(By.CSS_SELECTOR, "#car-list .car-card")
        self.assertGreaterEqual(len(cards), 1)
        print(f"\n    {len(cards)} car cards found")
        self.shot("tc3_cars")

    def test_4_login_form_validation(self):
        """TC4: Login form rejects an invalid email and a short password."""
        self.driver.get(BASE_URL + "/login")
        email = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type=email]")))
        email.send_keys("not-an-email")
        self.driver.find_element(By.CSS_SELECTOR, "input[type=password]").send_keys("123")
        self.driver.find_element(By.CSS_SELECTOR, "form button[type=submit]").click()
        self.wait.until(EC.text_to_be_present_in_element((By.TAG_NAME, "form"), "Enter a valid email"))
        self.assertIn("at least 6 characters", self.driver.find_element(By.TAG_NAME, "form").text)
        self.shot("tc4_login_validation")

    def test_5_post_ad_button_requires_login(self):
        """TC5: Clicking 'Post Ad' while logged out redirects to the login page."""
        self.driver.delete_all_cookies()
        self.driver.get(BASE_URL + "/")
        btn = self.wait.until(EC.element_to_be_clickable((By.ID, "post-ad-btn")))
        btn.click()
        self.wait.until(EC.url_contains("/login"))
        self.assertIn("next=%2Fpost-ad", self.driver.current_url)
        self.shot("tc5_post_ad_redirect")


if __name__ == "__main__":
    print(f"Testing {BASE_URL}")
    sys.argv = sys.argv[:1]
    unittest.main(verbosity=2)
