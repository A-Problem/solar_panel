from datetime import datetime

def get_date_and_time():
    date_and_time = str(datetime.now()).split(" ")
    date = date_and_time[0]
    time = (date_and_time[1].split("."))[0]
    return date, time


def append_solar_data(p_today, p_total, success, status):
    date, time = get_date_and_time()
    path = r"C:\Users\simon\Documents\Kode\solar_panel\data\solar_data_test.csv"
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"\n{date};{time};{p_today};{p_total};{success};{status}")


