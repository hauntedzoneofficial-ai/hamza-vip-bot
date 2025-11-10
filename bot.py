import time
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By

print("HAMZA VIP BOT GITPOD + NGROK PE 24/7 CHAL RAHA HAI!")

while True:
    print("Bot chal raha hai... (No card, no cloud, no fail!)")
    # Tera full bot code yahan daal
    # Example:
    options = uc.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    driver = uc.Chrome(options=options)
    try:
        driver.get("https://example.com")
        time.sleep(5)
        print("Task done!")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        driver.quit()
    time.sleep(60)
