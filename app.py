#  Team Members:
# Seif Ahmed 202206352
# Mazen Mohamed 202206233
# Youssef Belal 202206961
# (We all collaborated on the project together)


# Imports
import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.express as px

# Validation Function
#Seif Ahmed
def validate_symbol(symbol: str) -> bool:
    if not symbol:
        return False
    return symbol.isalpha()

# API & Data Fetching
# Seif Ahmed
def get_stock_data(symbol: str):
    try:
        stock = yf.Ticker(symbol)

        info = stock.info
        hist = stock.history(period="1mo")

        if hist.empty:
            return None, None

        return info, hist

    except:
        return None, None

# Data Processing
# Mazen Mohamed
def process_data(df: pd.DataFrame):
    df = df.copy()
    df.reset_index(inplace=True)

    # Moving Average
    df['MA_5'] = df['Close'].rolling(window=5).mean()

    # Daily Change
    df['Daily Change'] = df['Close'].pct_change()

    return df

# Visualization
# Youssef belal 
def plot_stock(df):
    fig = px.line(
        df,
        x='Date',
        y='Close',
        title='Stock Price Trend'
    )
    return fig

def plot_moving_average(df):
    fig = px.line(
        df,
        x='Date',
        y=['Close', 'MA_5'],
        title='Moving Average'
    )
    return fig

# UI & App
# All team member 
st.set_page_config(page_title="Stock App", layout="wide")

st.title(" Stock Market Analysis System")

symbol = st.text_input("Enter Stock Symbol (e.g., AAPL)").upper()

if st.button("Analyze"):

    if not validate_symbol(symbol):
        st.error(" Invalid Symbol")
    else:
        with st.spinner("Fetching data..."):

            info, data = get_stock_data(symbol)

            if data is None:
                st.error(" No data found")
            else:
                df = process_data(data)

                # Stock Info
                st.subheader("Stock Info")

                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Name:**", info.get("shortName", "N/A"))
                    st.write("**Sector:**", info.get("sector", "N/A"))

                with col2:
                    st.write("**Current Price:**", info.get("currentPrice", "N/A"))
                    st.write("**Market Cap:**", info.get("marketCap", "N/A"))

                # Charts
                st.subheader("Price Chart")
                st.plotly_chart(plot_stock(df), use_container_width=True)

                st.subheader(" Moving Average")
                st.plotly_chart(plot_moving_average(df), use_container_width=True)

                # Historical Data (آخر 7 أيام)
                st.subheader("Historical Data (Last 7 Days)")
                st.dataframe(df.tail(7))

                # Raw Data (كامل الشهر)
                with st.expander("Show Full Raw Data (1 Month)"):
                    st.dataframe(df)
