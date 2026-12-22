
def date_to_day(v_date): # Already recieves the value (the date) from a dictionary with key: "date"
    days_per_month_total = [0, 31, 59, 90, 120, 151, 181, 212, 243, 274, 304, 335]
    v_date = v_date.split(".")
    # print(f"date: {date} | day_nr: {day_nr}")
    return int(v_date[0]) + days_per_month_total[int(v_date[1]) - 1] # The date pluss the days elapsed before the given month
    
if __name__ == "__main__":
    date = "01.09.2026"
    x = date_to_day(date)


# First day: 1
# 01 = 31 :
# First day: 32
# 02 = 28
# First day: 60
# 03 = 31
# First day: 91
# 04 = 30
# First day: 121
# 05 = 31
# First day: 152
# 06 = 30
# First day: 182
# 07 = 31
# First day: 213
# 08 = 31
# First day: 244
# 09 = 30
# First day: 274
# 10 = 31
# First day: 305
# 11 = 30
# First day: 335
# 12 = 31
# Last day: 365
# At least for 2026