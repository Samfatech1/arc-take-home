# Moving Average Crossover Backtesting System

# Overview

This project implements a **Moving Average Crossover trading strategy** for Bitcoin (BTC/USDT) using historical Binance candlestick data. It performs signal generation, backtesting, trade logging, performance evaluation, and visualization of trading results.

The system evaluates the performance of the strategy on both **1-hour** and **4-hour** timeframes and compares the results against a Buy-and-Hold benchmark.


# Features

* Load and preprocess Binance historical OHLCV data
* Moving Average Crossover strategy
* Buy and Sell signal generation
* Portfolio backtesting with transaction costs
* Trade logging
* Strategy notification logging
* Portfolio equity curve generation
* Buy-and-Hold comparison
* Performance metrics calculation
* Visualization of trading results
* Support for multiple timeframes (1H and 4H)
* Export of results to CSV files

# Project Structure

arc_take_home/
│
├── data/
│   ├── BTCUSDT-klines-1h-2026-01-01_2026-07-16.csv
│   └── BTCUSDT-klines-4h-2026-01-01_2026-07-16.csv
│
├── outputs/
│   ├── comparison.csv
│   ├── trade_log_1h.csv
│   ├── trade_log_4h.csv
│   ├── notifications_1h.csv
│   ├── notifications_4h.csv
│   ├── price_signals_1h.png
│   ├── price_signals_4h.png
│   ├── equity_curve_1h.png
│   ├── equity_curve_4h.png
│   ├── drawdown_1h.png
│   ├── drawdown_4h.png
│   ├── trade_distribution_1h.png
│   └── trade_distribution_4h.png
│
├── src/
│   ├── main.py
│   ├── loader.py
│   ├── strategy.py
│   ├── backtester.py
│   ├── trade_logger.py
│   ├── notifier.py
│   ├── metrics.py
│   └── visualizer.py
│
├── requirements.txt
└── README.md


# Strategy

The strategy uses two Simple Moving Averages (SMAs):

* Fast Moving Average: **20 periods**
* Slow Moving Average: **50 periods**

# Buy Signal

A Buy signal is generated when the Fast Moving Average crosses **above** the Slow Moving Average.

# Sell Signal

A Sell signal is generated when the Fast Moving Average crosses **below** the Slow Moving Average.

The strategy executes trades on the next candle to avoid look-ahead bias.

# Performance Metrics

The project calculates the following metrics:

* Strategy Return
* Buy-and-Hold Return
* Annualized Volatility
* Sharpe Ratio
* Maximum Drawdown
* Total Number of Trades
* Win Rate
* Average Trade Return
* Best Trade
* Worst Trade
* Profit Factor
* Average Holding Time
* Largest Winning Trade
* Largest Losing Trade


# Visualizations

The system automatically generates:

* Price chart with Buy/Sell signals
* Portfolio equity curve
* Strategy drawdown chart
* Trade return distribution histogram

All charts are saved in the **outputs/** directory.


# Installation

Clone the repository:

git clone <repository-url>
cd arc_take_home

Create a virtual environment:

python -m venv venv

Activate the virtual environment.

Windows:

venv\Scripts\activate


Linux/macOS:
source venv/bin/activate

Install the required packages:

pip install -r requirements.txt


# Running the Project

Run the application using:

python src/main.py

The program will automatically:

* Load the 1-hour dataset
* Run the complete backtest
* Generate performance metrics
* Save charts and reports
* Repeat the process for the 4-hour dataset
* Generate a comparison report


# Outputs

After execution, the **outputs/** folder contains:

# CSV Reports

* trade_log_1h.csv
* trade_log_4h.csv
* notifications_1h.csv
* notifications_4h.csv
* comparison.csv

# Charts

* Price with Buy/Sell signals
* Equity Curve
* Drawdown
* Trade Distribution


# Assumptions

* Initial portfolio value: **$10,000**
* Transaction cost: **0.1%** per trade
* Trades are executed on the candle following the signal
* Historical Binance OHLCV data is assumed to be clean and complete


# Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib

# Author

Fatai Sanmi Amusa