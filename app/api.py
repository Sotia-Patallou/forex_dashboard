# app/api.py
import requests #allows you to send http requests using python.
from app.config import (
    BASE_URL,
    DEFAULT_TIMEOUT,
    DEFAULT_BASE, #insert currency
)

class ForexClient:
    def __init__(self, base_url: str = BASE_URL, timeout: int = DEFAULT_TIMEOUT):
        #instance attributes, they get saved on forexclient object when init runs, so others methods can reuse them. 
        self.base_url = base_url
        self.timeout = timeout

    def latest(self, base: str = DEFAULT_BASE, symbol: str = "EUR") -> dict:
        url = f"{self.base_url}/latest"
        params = {"base": base, "symbols": symbol}  # single symbol
        r = requests.get(url, params=params, timeout=self.timeout) #network call
        r.raise_for_status()
        return r.json() #converts the json text into a python dictionary 

    def historical(self, base: str = DEFAULT_BASE, symbol: str = "EUR",
                   start_date: str = "2024-01-01", end_date: str = "2024-01-31") -> dict:
        url = f"{self.base_url}/{start_date}..{end_date}" 
        params = {"base": base, "symbols": symbol}
        r = requests.get(url, params=params, timeout=self.timeout)
        r.raise_for_status()
        return r.json()



