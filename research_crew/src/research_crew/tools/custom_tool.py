from crewai.tools import tool
import yfinance as yf

@tool("fetch_stock_data")
def fetch_stock_data(ticker: str) -> str:
    """
    Fetches the last 1-month of stock price and volume data from Yahoo Finance.
    Takes a single stock ticker symbol (e.g., 'AAPL').
    Use this strictly for recent stock market prices.
    """
    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period="1mo")
        if data.empty:
            return f"No stock data found for ticker: {ticker}"
        # Keep it small to respect context window
        return data[['Close', 'Volume']].tail(5).to_string()
    except Exception as e:
        return f"Error fetching stock data for {ticker}: {e}"

@tool("fetch_financial_statements")
def fetch_financial_statements(ticker: str) -> str:
    """
    Fetches annual financial statements including income, gross profit, and margins for a specific company via Yahoo Finance.
    Takes a single stock ticker symbol (e.g., 'AAPL').
    Useful for addressing queries about 'profit', 'income', or 'margins'.
    """
    try:
        stock = yf.Ticker(ticker)
        financials = stock.financials
        if financials.empty:
            return f"No financial data found for ticker: {ticker}"
        # Returning the full financials table (approx 50 rows)
        return financials.to_string()
    except Exception as e:
        return f"Error fetching financial data for {ticker}: {e}"
