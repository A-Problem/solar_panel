from datetime import datetime


def parse_date(text): # Claudes perfect code
    for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            pass   # wrong format, try the next one
    raise ValueError(f"{text!r} is not a valid date")


def split_date(date): # Takes in a date in any standard format and returns three strings representing year, month and date
    for symb in date: # Find the seperator
        if not symb.isdigit():
            seperator = symb
            continue

    sep_date = date.split(seperator)
    if len(sep_date[0]) <= 2: # Date came first, format: DD-MM-YYYY. 
        sep_date.reverse() # Reversing list to format YYYY-MM-DD
    return sep_date, seperator # Returns the seperated date and the seperator


# def trim_df(df): # Converts CSV to DataFram and removes all False successes
#     return df[df["success"]] # All failed readings filtered out


# def df_month_daily_max(df, year, month):
#     if len(month) < 2:
#         month = "0" + month
#     success = trim_df(df) # Removes failed readings
#     month_interval = success[ success["date"].str.startswith(f"{year}-{month}") ]
#     return month_interval.groupby("date")["power_today"].max() # List of all biggest daily power values for that month
    