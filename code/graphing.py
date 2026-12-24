import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

from tools import parse_date


def daily_energy_bar(df, start, end):
    """Bar graph of energy produced per day, from start to end (inclusive)."""
    first = parse_date(start).isoformat()
    last = parse_date(end).isoformat()
    if first > last:
        raise ValueError(f"Start date {first} is after end date {last}")

    in_range = df[df["date"].between(first, last) & df["success"]]
    if in_range.empty:
        print(f"No readings between {first} and {last}")
        return

    daily = in_range.groupby("date")["power_today"].max()

    fig, ax = plt.subplots(figsize=(12, 4))
    ax.bar(pd.to_datetime(daily.index), daily.values)

    locator = mdates.AutoDateLocator()
    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator))

    ax.set_title(f"Daily energy production, {first} to {last}")
    ax.set_ylabel("kWh")
    ax.grid(axis="y")
    fig.tight_layout()
    plt.show()


def daily_power(df, date):
    iso = parse_date(date).isoformat()   # always YYYY-MM-DD
    one_day = df[(df["date"] == iso) & df["success"]]
    if one_day.empty:
        print(f"No readings for {iso}")
        return

    times = pd.to_datetime(one_day["date"] + " " + one_day["time"])

    fig, ax = plt.subplots()
    ax.plot(times, one_day["power_today"])
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.set_title(f"Energy produced on {iso}")
    ax.set_xlabel("Time of day")
    ax.set_ylabel("kWh")
    ax.tick_params(axis="x", rotation=45)
    ax.grid()
    fig.tight_layout()
    plt.show()


def production_rate(df, date):
    day = df[(df["date"] == date) & df["success"]]
    times = pd.to_datetime(day["date"] + " " + day["time"])

    hours = times.diff().dt.total_seconds() / 3600
    kw = day["power_today"].diff() / hours

    fig, ax = plt.subplots(figsize=(12, 4))
    ax.plot(times, kw)

    ax.xaxis.set_major_locator(mdates.HourLocator(interval=2))   # label every 2 hours
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.xaxis.set_minor_locator(mdates.MinuteLocator(byminute=[0, 30]))  # small ticks

    ax.tick_params(axis="x", rotation=45)
    ax.set_ylabel("Power production [kW]")
    ax.set_title(f"Rate of Power Production on {date}")
    fig.tight_layout()
    plt.grid()
    plt.show()

if __name__ == "__main__":
    path = r"C:\Users\simon\Documents\Kode\solar_panel\data\solar_data_generated.csv"
    df = pd.read_csv(path, sep=";") # CSV converted to DataFrame format
    
    start_date = "2026-06-15"
    end_date = "2026-07-30"
    # daily_energy_bar(df, start_date, end_date)
    production_rate(df, start_date)

# My code before claude upgraded it #

# def month_daily_power(df, date): # Takes in a DataFrame and a date and plots power progression for each day in that month
#     days_per_month_total = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

#     sep_date, seperator = split_date(date)
#     if len(sep_date) < 3:
#         raise SyntaxError(f"{date} is not a valid date.")

#     year = sep_date[0]
#     month = sep_date[1]

#     for i in range(1, days_per_month_total[int(month)+1]):
#         if i < 10:
#             day = "0" + str(i)
#         else: 
#             day = str(i)
#         date = year + seperator + month + seperator + day
        
#         one_day = df[ (df["date"] == date ) & (df["success"]) ]
#         timestamps = []
#         for elem in one_day["time"]:
#             timestamps.append(time_to_nr(elem))

#         plt.plot(timestamps, one_day["power_today"],label=f"{day}.")

#     plt.tick_params(axis="x", rotation=45)
#     plt.title(f"Daily power production for {year}.{month}")
#     plt.grid()
#     plt.tight_layout()
#     plt.legend()
#     plt.show()


# def daily_power(df, date):
#     sep_date, seperator = split_date(date)
#     if len(sep_date) < 3:
#         raise SyntaxError(f"{date} is not a valid date.")

#     year = sep_date[0]
#     month = sep_date[1]
#     day = sep_date[2]


#     one_day = df[ (df["date"] == date ) & (df["success"]) ]
#     timestamps = []
#     for elem in one_day["time"]:
#         timestamps.append(time_to_nr(elem))

#     plt.plot(timestamps, one_day["power_today"],label=f"{date}")

#     plt.tick_params(axis="x", rotation=45)
#     plt.title(f"Power production for {date}")
#     plt.xlabel(f"Fraction of day passed")
#     plt.ylabel(f"kWh")
    
#     plt.grid()
#     plt.tight_layout()
#     plt.legend()
#     plt.show()


# def month_daily_power_bar(df, date):
#     sep_date, seperator = split_date(date)
#     print(sep_date)
#     year = sep_date[0]
#     month = sep_date[1]
#     month_daily_max = df_month_daily_max(df, year, month)


#     plt.bar(pd.to_datetime(month_daily_max.index), month_daily_max.values)
#     plt.tick_params(axis="x", rotation=45)
#     plt.ylabel("kWh")
#     plt.title("Daily production")
#     plt.show()
#     return None