import matplotlib.pyplot as plt
import csv
from dates_and_times_to_nr import date_to_nr
from dates_and_times_to_nr import time_to_nr

path = r"C:\Users\simon\Documents\Kode\solar_panel\data\solar_data_test.csv"
with open(path, "r", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f, delimiter=";"):
        line = {
            "date": date_to_nr(row["date"]),
            "time": time_to_nr(row["time"]),
            "power_today": row["power_today"],
            "power_total": row["power_total"],
            "success": bool(row["success"]),
            "status": row["status"]
        }

    