from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os

# ===== Function to load config =====
def load_config(file_path):
    config = {}
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            if "=" in line:
                key, value = line.strip().split("=", 1)
                config[key.strip()] = value.strip()
    return config

# ===== Load config =====
config_file = r"C:\Users\Mihir Goswami\Desktop\projects\random_scripts\config.txt"
cfg = load_config(config_file)

CONTACT_NAME = cfg.get("CONTACT_NAME", "")
MESSAGE = cfg.get("MESSAGE", "")
INTERVAL_SECONDS = int(cfg.get("INTERVAL_SECONDS", 60))
NUM_MESSAGES = int(cfg.get("NUM_MESSAGES", 1))

# ===== Initialize browser =====
driver = webdriver.Chrome()
driver.get("https://web.whatsapp.com")
print("Scan QR code to log in to WhatsApp Web")
time.sleep(30)  # Time to scan QR

# ===== Find the chat =====
search_box = driver.find_element(By.XPATH, '//div[@aria-label="Search input textbox"]')
search_box.click()
search_box.send_keys(CONTACT_NAME)
time.sleep(2)
search_box.send_keys(Keys.ENTER)
time.sleep(2)

# ===== Send messages =====
for i in range(NUM_MESSAGES):
    msg_box = driver.find_element(By.XPATH, '//div[@aria-label="Type a message"]')
    msg_box.send_keys(MESSAGE)
    msg_box.send_keys(Keys.ENTER)
    print(f"✅ Sent message {i+1}")
    time.sleep(INTERVAL_SECONDS)

driver.quit()
