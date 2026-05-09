# Simplified Trading Bot - Binance Futures Testnet

## Features

- MARKET and LIMIT orders
- BUY and SELL support
- CLI validation
- Logging and error handling
- Structured reusable code

## Setup

```bash
pip install -r requirements.txt
```

Create `.env` file:

```env
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

## Run MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Run LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 90000
```

## Bonus Feature

Implemented Enhanced CLI UX with:

- Input validation
- Structured CLI arguments
- Order request summary
- Clear response formatting
- Success/failure feedback
- Error handling messages
