import requests
from datetime import datetime

def check_site():
    url = "https://www.python.org"
    try:
        response = requests.get(url)
        print(f"Website Reachable. Status Code: {response.status_code}")
        print(f"Checked at: {datetime.now()}")
    except requests.exceptions.RequestException as e:
        print("Error connecting to python.org:", e)

check_site()