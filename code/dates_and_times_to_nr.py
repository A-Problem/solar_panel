# This file contains functions converting clock time and dates into numbers which allows for accurate graphing with respect to time 

# Turns out pandas has a function (to_datetime) that does everything here way better, so I'm just using that instead

def date_to_nr(date): # Recieves a date
    # Days elapsed in year at start of month:
    #                      01  02  03  04  05   06   07   08   09   10   11   12
    days_per_month_total = [0, 31, 59, 90, 120, 151, 181, 212, 243, 274, 304, 335]

    for symb in date: # Find the seperator
        if not symb.isdigit():
            seperator = symb
            continue

    date = date.split(seperator)
    if len(date[0]) >= 4: # Year came first, format: YYYY-MM-DD. Reversing list 
        date.reverse()

    nr = int(date[0]) + days_per_month_total[int(date[1]) - 1] # The date pluss the days elapsed before the given month
    # print(f"date: {date} | nr: {nr}")
    return nr

def time_to_nr(time):
    for symb in time: # Find the seperator
        if not symb.isdigit():
            seperator = symb
            continue

    time = time.split(seperator)
    hours = float(time[0])
    minutes = float(time[1])
    seconds = float(time[2])

    seconds_total = (60 * 60 * hours) + (60 * minutes) + seconds

    nr = seconds_total / (24 * 60 * 60) # Seconds divided by total amount of seconds in a day
    # print(f"time: {time} | nr_sec: {nr}")
    # print(f"(60 * 60 * {hours}) + (60 * {minutes}) + {seconds} =\n{60*60*hours} + {60*minutes} + {seconds}=\n{seconds_total}")
    # print(f"total_seconds/seconds_in_day = {seconds_total} / {24*60*60} = {seconds_total/(24*60*60)}")
    return nr


# def year_to_days(year):

# Days elapsed since start of 2026:
#                        26 27   28   29   30   31   32   33   34   35   36
# days_per_year_total = [0, 365, 366, 365, 365, 365, 366, 365, 365, 365, 366]

#     days = 0
#     elapsed = year - 2026
#     if (year - 2026) < 0: # Checks if year is in the past (I guess)
#         return 0
#     for i in range(elapsed):
#         if ((elapsed - 2) % 4 == 0):
#             days += 
#         days += 365
        
#         # 2, 6, 10, 14, 18
#         #=0, 4, 8, 12, 16
#         #=4(n+2)  


def date_and_time_to_nr(date, time):
    return date_to_nr(date) + time_to_nr(time)


if __name__ == "__main__":
    date = "2026-12-01"
    time = "13-07-26"

    t = date_and_time_to_nr(date, time)
    print(t)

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