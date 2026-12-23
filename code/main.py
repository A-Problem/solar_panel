from fetch_and_filter import request_webdata
from fetch_and_filter import filter_webdata
from write import append_solar_data
import logging
import requests

logging.basicConfig(filename=r"C:\Users\simon\Documents\Kode\solar_panel\data\errors.log",
                    format="%(asctime)s %(message)s")

try:
    p_today, p_total, success, status = filter_webdata(request_webdata())
    append_solar_data(p_today, p_total, success, status)

except requests.Timeout:
    logging.error("Timeout: Request timed out")
    append_solar_data(0.0, 0.0, "False", "Timeout")

except requests.ConnectTimeout as e:
    logging.error(f"ConnectTimeout: Network error code {e.response.status_code}")
    append_solar_data(0.0, 0.0, "False", "ConnectTimeout")

except requests.HTTPError as e:
    logging.error(f"HTTPError: status_code: {e.response.status_code}")
    append_solar_data(0.0, 0.0, "False", "HTTPError")

except ValueError:
    logging.error(f"ValueError: Blank or missing value")
    append_solar_data(0.0, 0.0, "False", "ValueError")

except PermissionError:
    logging.error(f"PermissionError: Write-to file might be open in another program")
    append_solar_data(0.0, 0.0, "False", "PermissionError")

except Exception as e:
    logging.exception(f"Error: {e}")
    append_solar_data(0.0, 0.0, "False", "Unkown")

# import sys
# print("lol: ",sys.executable.replace("python.exe", "pythonw.exe"))