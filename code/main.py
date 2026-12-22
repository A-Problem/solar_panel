from fetch_and_filter import request_webdata
from fetch_and_filter import filter_webdata
from write import append_solar_data
import logging
import requests

logging.basicConfig(filename=r"C:\Users\simon\Documents\Kode\solar_panel\data\errors.log",
                    format="%(asctime)s %(message)s")

try:
    p_today, p_total = filter_webdata(request_webdata())
    append_solar_data(p_today, p_total)
except (requests.RequestException, ValueError, OSError):
    logging.exception("Reading failed")

import sys
print("lol: ",sys.executable.replace("python.exe", "pythonw.exe"))