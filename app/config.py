# app/config.py
from datetime import date, timedelta

# Public API root
BASE_URL = "https://api.frankfurter.app"

# Simple defaults - starting values:
DEFAULT_BASE = "USD"
#DEFAULT_SYMBOLS = ("EUR", "GBP")
DEFAULT_TIMEOUT = 10 #if network call takes longer tham this, requests raises a timeout error 
#to avoid UI hanging forever 
def default_date_range(days: int = 30) -> tuple[str, str]: #
#only use to prefill the date pickers in the sidebar 
    end = date.today() #get todays date 
    start = end - timedelta(days=days)
    return start.isoformat(), end.isoformat() #isoformat prodices YYYY-MM-DD,which is waht API expected in the url path. 

#tuple an order collection cannot change, an order collection that can change. i pick tuple for default_symbols
#because are constants,using tuple is like " this shouldnt be edited at runtime "

# the API needs dates in the URL as strings. so the function per returns strings,in the UI we convert those  strings to date object for the date picker 