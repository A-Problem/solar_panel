After having no luck with costumer support pertaining to access to our solar panel data on a certain companies cloud network, I decided to just log the data myself.

How it works:
When on my local home network, I can request data from the wifi stick connected to the solar power DC-AC converter and get numbers for daily_power and total_power (fetch_and_filter.py). These values are then logged into solar_data.csv along with the date and time and status of the wifi stick (write.py).
With the help of Windows Task Scheduler, I run main.py and get a new entry every 10 minutes. main.py also logs any errors that appeared during the process

The functions in graphing.py serve to let the user graph the solar panel data in a few different ways. All functions take in a pandas.DataFrame object and show a plot when closing.
