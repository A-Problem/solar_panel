import requests
import re
from datetime import datetime

def request_webdata(): # .122 is a static IP for my /24 network
    r = requests.get("http://192.168.1.122/status.html",
                    auth=("admin", "admin"), timeout=10)
    print("Web Request Status:", r.status_code)
    r.raise_for_status() # Raises exception if request fails or some other exception occurs

    path = r"C:\Users\simon\Documents\Kode\solar_panel\data\latest_webdata.txt"
    with open(path, "w", encoding="utf-8") as f: # Just some debug really
        f.write(f"{datetime.now()}\n{r.text}")

    return r.text    

def filter_webdata(data):
    power_today = var_value_search(data, 'webdata_today_e')
    power_total = var_value_search(data, 'webdata_total_e')
    return power_today, power_total

def var_value_search(data, name):
    match = re.search(rf'{name} = "([^"]*)"', data)
    if match is None:
        raise ValueError(f"{name} not found on the page")
    if match.group(1) == "":
        raise ValueError(f"{name} is blank (most likely wrong authentification password)")
    return float(match.group(1))


if __name__ == "__main__":
    webdata = request_webdata()
    # print(status_code)
    filter_webdata(webdata)
