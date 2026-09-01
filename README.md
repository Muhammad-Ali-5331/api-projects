# API Projects

A collection of four Python projects built around public APIs — a Tkinter quote app, a weather-based rain alert, a stock price monitor with SMS news alerts, and a planned ISS position tracker.

---

## Projects

### 1. 🎤 Kanye Quotes
A Tkinter desktop app that fetches and displays a random Kanye West quote on every button click, styled with a custom background and Kanye face button.

**How it works:**
- Sends a GET request to `https://api.kanye.rest` on launch and on every button click
- Extracts the `"quote"` field from the JSON response
- Updates the canvas text in place — no window refresh needed

**API used:** [kanye.rest](https://api.kanye.rest) — free, no key required

**Files:**
```
Kanye Quotes/
├── main.py
├── background.png   # Canvas background image
└── kanye.png        # Button image
```

**Run:**
```bash
cd "Kanye Quotes - Getting Quotes Through API"
pip install requests
python main.py
```

---

### 2. 🌧️ Rain Alert
Checks the 12-hour weather forecast for a set location using the OpenWeatherMap One Call API and prints the weather condition codes — the foundation for a rain alert that sends a notification when rain is expected.

**How it works:**
- Calls the OpenWeatherMap One Call API with a hardcoded lat/lon (Lahore, Pakistan)
- Iterates over the hourly forecast and collects weather condition codes
- Codes below 700 indicate rain/snow — any such code in the next 12 hours means bring an umbrella

**API used:** [OpenWeatherMap One Call API 3.0](https://openweathermap.org/api/one-call-3) — requires a free API key

**Files:**
```
Rain Alert - Using API/
├── main.py          # Forecast fetch and code extraction
└── forecastdata.py  # Empty — scratch file
```

**Setup:**
```bash
cd "Rain Alert - Using API"
pip install requests
```

Replace the API key placeholder in `main.py`:
```python
my_api_key = "your_openweathermap_api_key"
```

To change the location, update `lat` and `lon` in `parameters`.

**Run:**
```bash
python main.py
```

> **Note:** The One Call API 3.0 requires a paid subscription plan on OpenWeatherMap. Use One Call API 2.5 (`/data/2.5/onecall`) as a free alternative by changing the URL in `main.py`.

---

### 3. 📈 Stock Trading News Alert
Monitors Tesla's (TSLA) daily stock price, calculates the percentage change from the previous close, fetches the top 4 related news articles, and sends an SMS summary via Twilio.

**How it works:**
1. Fetches daily stock data from Alpha Vantage — extracts the last two closing prices
2. Calculates percentage change between them
3. Fetches the top 4 Tesla news articles from NewsAPI for the same date range
4. Formats a message combining headlines and descriptions
5. Sends it as an SMS via Twilio: `TSLA: ↑ 3.5% <article titles + descriptions>`

**APIs used:**

| API | Purpose | Key required |
|---|---|---|
| [Alpha Vantage](https://www.alphavantage.co/) | Daily stock prices | Free |
| [NewsAPI](https://newsapi.org/) | Top news articles | Free |
| [Twilio](https://www.twilio.com/) | Send SMS | Free trial |

**Files:**
```
Stock Trading News Alert Project/
└── main.py
```

**Setup:**
```bash
cd "Stock Trading News Alert Project"
pip install requests twilio pandas
```

Fill in the empty strings in `main.py`:
```python
parameters_stockdata = { "apikey": "your_alpha_vantage_key" }
parameters_news      = { "apiKey": "your_newsapi_key" }
account_sid = "your_twilio_account_sid"
auth_token  = "your_twilio_auth_token"
# from_ and to_ phone numbers in client.messages.create()
```

**Run:**
```bash
python main.py
```

> **Note:** The stock percentage change threshold (currently commented out) is set to ±5%. Uncomment the `if/elif/else` block in `main.py` to only send alerts when the change exceeds 5%.

---

### 4. 🛸 ISS Position Checker
>  tracks the International Space Station's current position via a public API and sends an email notification when the ISS passes overhead at night.

---

## Setup Summary

| Project | Extra Install |
|---|---|
| Kanye Quotes | `pip install requests` |
| Rain Alert | `pip install requests` + OpenWeatherMap key |
| Stock Alert | `pip install requests twilio pandas` + 3 API keys |
| Kanye Quotes | No key required |
| ISS Position Checker | `pip install requests` + Open Notify (Free API) |

`tkinter` is part of the Python standard library.

---

## Concepts Covered

| Concept | Projects |
|---|---|
| GET requests + JSON parsing | All |
| API key auth (query params) | Rain Alert, Stock Alert |
| Tkinter canvas + button with images | Kanye Quotes |
| `islice` for efficient dict slicing | Stock Alert |
| SMS sending via Twilio | Stock Alert |
| Hourly weather code parsing | Rain Alert |
