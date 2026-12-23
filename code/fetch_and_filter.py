import requests
import re
from datetime import datetime

def request_webdata(): # Requests the java text programmed into the network device
    r = requests.get("http://192.168.1.122/status.html",
                    auth=("admin", "admin"), timeout=10)
    r.raise_for_status() # Raises exception if request fails or some other exception occurs

    path = r"C:\Users\simon\Documents\Kode\solar_panel\data\latest_webdata.txt"
    with open(path, "w", encoding="utf-8") as f: # Just some debug really
        f.write(f"{datetime.now()}\n{r.text}")
    return r.text       

def filter_webdata(data): # Executes var_value_search twice to return the daily and total power
    power_today = var_value_search(data, 'webdata_today_e')
    power_total = var_value_search(data, 'webdata_total_e')
    return power_today, power_total, "True", "Normal"

def var_value_search(data, name): # Searches for a variable name and returns the value associated with that variable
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
