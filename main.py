from fetch_and_filter import request_webdata
from fetch_and_filter import filter_webdata
from write import append_solar_data

# text = request_webdata()
# p_today, p_total = filter_webdata(text)
# append_solar_data(p_today, p_total)


append_solar_data(filter_webdata(request_webdata())[0], filter_webdata(request_webdata())[1])
# append_solar_data(filter_webdata(request_webdata()))