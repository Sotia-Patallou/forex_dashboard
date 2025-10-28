# app/dashboard.py
import datetime #python library for dates(we need todays date)
from pathlib import Path #filesystem paths
import streamlit as st #web UI framework
from app.api import ForexClient
from app.plot import plot_exchange_rate
from app.config import default_date_range

def run_dashboard():
    # configure the default settings of the page 
    st.set_page_config(page_title="Forex Analytics Dashboard", page_icon="💱", layout="wide")

    css_path = Path(__file__).with_name("styles.css")
    if css_path.exists(): #reads the entire file 
        # injects the css into the page ,read_text: gets replaced with the actual css contents
        st.markdown(f"<style>{css_path.read_text()}</style>", unsafe_allow_html=True) #instead of treating it like a plain text

    st.title("💱 Forex Analytics Dashboard")

    # Sidebar filters
    st.sidebar.header("🎛️ Filters")
    currency_options = ["— Select —", "USD", "EUR", "GBP", "JPY", "CHF", "AUD", "CAD"]

    # Form so nothing runs until the user clicks Apply
    with st.sidebar.form("filters_form", clear_on_submit=False):
        base = st.selectbox("Base Currency", currency_options, index=0, key="base_currency")
        symbol = st.selectbox("Target Currency", currency_options, index=0, key="target_currency")

        start_iso, end_iso = default_date_range()  # just initial values, last 30 days
        start_date = st.date_input("Start Date", datetime.date.fromisoformat(start_iso), key="start_date")
        end_date   = st.date_input("End Date", datetime.date.fromisoformat(end_iso), key="end_date")
     
     # renders the apply method 
        submitted = st.form_submit_button("Apply")

    # Do nothing until Apply is clicked, if the user hasnt click apply yet (no API call)
    # stop the function right here unless the user pressed apply
    if not submitted:
        return

    # Simple validation
    if base == "— Select —" or symbol == "— Select —":
        st.warning("Please choose both a base and a target currency.")
        return
    if base == symbol:
        st.warning("Base and target currencies must be different.")
        return
    if start_date >= end_date:
        st.warning("Start date must be before end date.")
        return

    # Create a client (simple: one per Apply click)
    client = ForexClient() 

    # === Historical chart ===
    st.subheader("📈 Historical Exchange Rate")
    with st.spinner("Fetching data..."):
        hist = client.historical(
            base=base,
            symbol=symbol,
            start_date=str(start_date),
            end_date=str(end_date),
        )
        # build  plotly figure and render in streamlit 
        fig = plot_exchange_rate(hist, symbol) #hist dictiory of historical rated from API client, symbol trget currecny string
        fig.update_layout(title_x=0.0)  # keep title left
        st.plotly_chart(fig, use_container_width=True)#charts expands to the page width,making it responsive, to ensure better fit across screen

    # === Latest metric ===
    st.subheader("📊 Latest Exchange Rate")
    with st.spinner("Fetching latest..."):
        latest = client.latest(base=base, symbol=symbol) #calls the API clients latest() method, makes an http get request. 
#from the "rates" object it use the choosen symbol key. 
    st.metric(label=f"{base} ➡ {symbol}", value=latest["rates"][symbol])

if __name__ == "__main__":
    run_dashboard()
