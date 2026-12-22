import requests
import re
from datetime import datetime

def request_webdata(): # .122 is a static IP for my /24 network
    r = requests.get("http://192.168.1.122/status.html",
                    auth=("admin", "admin"), timeout=10)

    path = r"C:\Users\simon\Documents\Kode\solar_panel\data\latest_webdata.txt"
    with open(path, "w") as f:
        f.write(f"{datetime.now()}\n{r.text}")
    
    if r.status_code == 200:
        return str(r.text)
    elif r.status_code == 401:
        return str("")        
    else:
        print(f"[request_webdata] : Error")
        return str("")        
        

def filter_webdata(data):
    power_today = (re.search(r'webdata_today_e = "([^"]*)"', data)).group(1) # Only need the number so we use .group(1)
    # print(f"[filter_webdata] : power_today: {power_today}")
    power_total = (re.search(r'webdata_total_e = "([^"]*)"', data)).group(1)
    # print(f"[filter_webdata] : power_total: {power_total}")
    return power_today, power_total



if __name__ == "__main__":
    webdata = request_webdata()
    # print(status_code)
    filter_webdata(webdata)
