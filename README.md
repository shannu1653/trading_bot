# 🚀 Binance Futures Trading Bot (Testnet)

A modular Python-based CLI trading bot for placing **MARKET, LIMIT, and STOP-LIMIT orders** on **Binance USDT-M Futures Testnet**.

Designed with clean architecture, validation, logging, and error handling — suitable for real-world trading system foundations.

---

## 📌 Features

- ✅ Place **MARKET orders** (instant execution)  
- ✅ Place **LIMIT orders** (price-based execution)  
- ✅ Place **STOP-LIMIT orders** (trigger-based strategy) 🔥  
- ✅ Supports both **BUY** and **SELL**  
- ✅ CLI-based input using `argparse`  
- ✅ Input validation (invalid values handled properly)  
- ✅ Structured project architecture (separation of concerns)  
- ✅ Logging of API requests, responses, and errors  
- ✅ Environment-based API key management (`.env`)  

---

## 🧱 Project Structure

trading_bot/
│
├── bot/
│ ├── client.py # Binance client setup
│ ├── orders.py # Order execution logic
│ ├── validators.py # Input validation
│ ├── logging_config.py # Logging setup
│
├── cli.py # CLI entry point
├── .env # API keys (not committed)
├── requirements.txt
├── README.md
└── bot.log # Logs (generated after execution)


---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <your_repo_link>
cd trading_bot
``` 
### 2️⃣ Install Dependencies
pip install -r requirements.txt


### 3️⃣ Configure Environment Variables
Create a .env file:
API_KEY=your_api_key_here
API_SECRET=your_api_secret_here

### 4️⃣ Binance Testnet Setup
Register: https://testnet.binancefuture.com
Generate API keys
Enable Futures Testnet access


### ▶️ Usage Examples
🔹 MARKET Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```
🔹 LIMIT Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 71000 
```
🔹 STOP-LIMIT Order (Bonus Feature) 🔥
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP --quantity 0.002 --price 71000 --stop_price 71200
```

### 📌 Logic:
When price reaches 71200 → trigger
Then places LIMIT order at 71000
📊 Sample Output
### 📌 Order Request Summary
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.002

⏳ Placing order...

✅ Order Success
Order ID: 123456789
Status: NEW
Executed Qty: 0.000
Avg Price: 0.00
📁 Logging

All API requests, responses, and errors are logged in:

bot.log

Example:

2026-03-25 12:00:00 - INFO - Order placed successfully
### ⚠️ Important Notes
Binance Futures requires minimum notional value ≥ 100 USDT
LIMIT orders execute only when market price matches the limit
STOP orders require both price and stop_price
Testnet may delay execution (simulated liquidity)
### 🛡 Error Handling

The application handles:

Invalid inputs (wrong side/type/values)
Missing parameters
API errors from Binance
Network failures
### 🚀 Future Improvements
📊 Real-time market price integration
📈 Strategy-based auto trading (Grid / DCA)
🎛 Interactive CLI menu (Click/Typer)
🌐 Web dashboard (Streamlit / React)

### 👨‍💻 Author
Shanmukha Penta