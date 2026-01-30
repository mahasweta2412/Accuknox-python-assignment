import requests
import time
import logging

APP_URL = "https://www.google.com"

logging.basicConfig(filename="app_health.log",
                    level=logging.INFO,
                    format="%(asctime)s - %(message)s")

def check_app():
    try:
        response = requests.get(APP_URL, timeout=5)

        if response.status_code == 200:
            print("Application is UP")
            logging.info("Application UP")
        else:
            print("Application is DOWN")
            logging.warning("Application DOWN")

    except:
        print("Application not reachable")
        logging.error("Application not reachable")

while True:
    check_app()
    time.sleep(5)
