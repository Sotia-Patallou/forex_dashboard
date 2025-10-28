# test_api.py

#from app.api import get_latest_rates, get_historical_rates

#print(get_latest_rates(base="USD", symbols=["EUR", "JPY"]))
#print(get_historical_rates(base="USD", symbol="EUR", start_date="2024-01-01", end_date="2024-01-10"))

from app.api import ForexClient

def main():
    client = ForexClient()

    # --- latest: test one target at a time ---
    for sym in ("EUR", "JPY"):
        latest = client.latest(base="USD", symbol=sym)
        rate = latest["rates"][sym]
        print(f"Latest USD -> {sym}: {rate}")

    # --- historical: short range for one pair ---
    hist = client.historical(
        base="USD",
        symbol="EUR",
        start_date="2024-01-01",
        end_date="2024-01-10",
    )
    print("Historical USD -> EUR (first few days):")
    for day, values in list(hist["rates"].items())[:3]:
        print(f"  {day}: {values['EUR']}")

if __name__ == "__main__":
    main()
