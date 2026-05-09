import argparse
import os
from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import validate_order_input
from bot.logging_config import setup_logger


def main():
    load_dotenv()
    logger = setup_logger()

    parser = argparse.ArgumentParser(
        description="Simplified Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Required for LIMIT orders")

    args = parser.parse_args()

    try:
        symbol, side, order_type, quantity, price = validate_order_input(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\nORDER REQUEST SUMMARY")
        print("----------------------")
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Order Type : {order_type}")
        print(f"Quantity   : {quantity}")
        if order_type == "LIMIT":
            print(f"Price      : {price}")

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        base_url = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")

        if not api_key or not api_secret:
            raise ValueError("API key and secret are missing. Please check your .env file.")

        client = BinanceFuturesClient(api_key, api_secret, base_url, logger)
        order_service = OrderService(client)

        response = order_service.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        print("\nORDER RESPONSE DETAILS")
        print("----------------------")
        print(f"Order ID    : {response.get('orderId')}")
        print(f"Status      : {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price   : {response.get('avgPrice', 'N/A')}")

        print("\nSUCCESS: Order placed successfully.")

    except Exception as e:
        logger.error(f"FAILED: {str(e)}")
        print(f"\nFAILED: {str(e)}")


if __name__ == "__main__":
    main()
