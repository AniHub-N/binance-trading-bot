# Binance Trading Bot

A modular Python based trading bot for the **Binance Futures Testnet** that allows users to place **MARKET** and **LIMIT** orders via a command line interface. The project also includes an optional **Streamlit dashboard** for a simple graphical interface.

---

## Features

- Place **MARKET** and **LIMIT** orders
- Supports both **BUY** and **SELL** operations
- Binance Futures Testnet REST API integration
- Secure API key management using `.env`
- Input validation
- Request and response logging
- Exception handling with informative error messages
- Modular project structure
- Optional Streamlit web interface

---

## Project Structure

```
Tradingbot/
│
├── bot/
│   ├── __init__.py
│   ├── cli.py
│   ├── client.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading_bot.log
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AniHub-N/binance-trading-bot.git
cd binance-trading-bot
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

Example:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

Obtain API credentials from the **Binance Futures Testnet**.

---

## Command Line Usage

### MARKET BUY

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### MARKET SELL

```bash
python main.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### LIMIT BUY

```bash
python main.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 62000
```

### LIMIT SELL

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000
```

---

## Streamlit Dashboard

Launch the web interface using:

```bash
streamlit run app.py
```

The dashboard provides:

- Account balance overview
- Open orders count
- MARKET and LIMIT order placement
- Order response display

---

## Logging

Application logs are stored in:

```
logs/trading_bot.log
```

Each request records:

- HTTP endpoint
- Request parameters
- API response
- Errors (if any)

---

## Technologies Used

- Python 3
- Requests
- Streamlit
- Python-dotenv
- Binance Futures Testnet REST API

---

## Notes

- This project uses the **Binance Futures Testnet** and does **not** execute real trades.
- API credentials are intentionally excluded from the repository.
- The implementation uses direct REST API calls instead of the Binance SDK for improved compatibility with the Futures Testnet.

---
## Closing Note

Thank you for checking out this project.

I hope the code is easy to understand and well organized. If you have any feedback or ideas for improvement, I'd genuinely appreciate hearing them...

## Author

**Anirudh Nallajarla**

**GitHub:** [AniHub-N](https://github.com/AniHub-N)

**LinkedIn:** [Anirudh Nallajarla](https://www.linkedin.com/in/anirudh-nallajarla/)
