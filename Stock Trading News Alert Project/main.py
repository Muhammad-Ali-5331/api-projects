# ----------------------------- Importing Libraries ---------------------------------- #
import pandas  # Library for data manipulation (though not used here in this script)
import requests  # Library to send HTTP requests to APIs
from itertools import islice  # To slice iterators in a memory-efficient way
import datetime  # For working with dates

# ----------------------------- Constants ---------------------------------- #
STOCK = "TSLA"  # Stock ticker symbol for Tesla
COMPANY_NAME = "Tesla Inc"  # Name of the company to fetch related news
message_to_send = ""  # Placeholder for the news message to send via SMS

# Parameters for the Alpha Vantage Stock API
parameters_stockdata = {
    "function": "TIME_SERIES_DAILY",  # API function to get daily stock prices
    "symbol": STOCK,  # Stock ticker symbol
    "datatype": "json",  # Desired response format
    "apikey": ""  # Add your Alpha Vantage API key here
}

# ----------------------------- Getting Stock Prices ---------------------------------- #
# Sending a GET request to fetch stock price data
request_stock_info = requests.get("https://www.alphavantage.co/query", params=parameters_stockdata)
stock_data = request_stock_info.json()  # Parsing the response JSON

# Extracting stock data for the last two days
two_days_data = list(islice(stock_data["Time Series (Daily)"].items(), 2))

# Getting the closing prices for the last two days
yesterday_close_price = float(two_days_data[0][1]["4. close"])  # Closing price for the most recent day
day_before_yesterday_close_price = float(two_days_data[1][1]["4. close"])  # Closing price for the previous day

# Calculating the percentage change in stock price
percentage_change = round(((yesterday_close_price - day_before_yesterday_close_price) /
                           day_before_yesterday_close_price) * 100, 2)

# Uncomment the below lines for additional stock price analysis
# if percentage_change >= 5:
#     print(f"The stock price increased by {percentage_change:.2f}%, which is 5% or more.")
# elif percentage_change <= -5:
#     print(f"The stock price decreased by {abs(percentage_change):.2f}%, which is 5% or more.")
# else:
#     print(f"The stock price changed by {percentage_change:.2f}%, which is less than 5%.")

# ----------------------------- Fetching News ---------------------------------- #
# Parameters for the News API
parameters_news = {
    "q": COMPANY_NAME,  # Company name to search news about
    "language": "en",  # Language filter for news
    "from": f"{two_days_data[1][0]}",  # News from the date of the day before yesterday
    "to": f"{datetime.date.today()}",  # News up to today's date
    "sortBy": "popularity",  # Sort news by popularity
    "apiKey": ""  # Add your News API key here
}

# Sending a GET request to fetch news articles
request_news = requests.get("https://newsapi.org/v2/everything", params=parameters_news)
data = request_news.json()  # Parsing the response JSON

# Extracting the top 4 news articles
articles = [article for article in data["articles"][:4]]

# Formatting the message to send, combining titles and descriptions of the articles
for article in articles:
    message_to_send += f"{article['title']} " + f"{article['description']}" + "\n"

# ----------------------------- Sending SMS with Twilio ---------------------------------- #
from twilio.rest import Client  # Twilio library for sending SMS

# Twilio Account SID and Authentication Token (add your credentials here)
account_sid = ""  # Twilio account SID
auth_token = ""  # Twilio auth token
client = Client(account_sid, auth_token)  # Twilio client instance

# Sending the SMS
message = client.messages.create(
    from_="",  # Twilio phone number
    to="",  # Recipient's phone number
    body=f"{STOCK}: ↑ {percentage_change}% " + message_to_send  # Message content
)

# Printing the message status
print(message.status)