import argparse

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    ValidationError,
)


def build_parser():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading symbol (e.g., BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order side"
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Limit price (required for LIMIT orders)"
    )
    
    return parser


def run():
    parser = build_parser()
    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price)

        if order_type == "LIMIT" and price is None:
            parser.error("--price is required for LIMIT orders.")

        manager = OrderManager()

        if order_type == "MARKET":
            response = manager.place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
            )
        else:
            response = manager.place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price,
            )

        print("\n========== ORDER SUMMARY ==========")
        print(f"Symbol        : {response.get('symbol')}")
        print(f"Side          : {response.get('side')}")
        print(f"Order Type    : {response.get('type')}")
        print(f"Status        : {response.get('status')}")
        print(f"Order ID      : {response.get('orderId')}")
        print(f"Executed Qty  : {response.get('executedQty')}")

        avg_price = response.get("avgPrice") or response.get("price")

        print(f"Average Price : {avg_price}")
        print("===================================\n")

    except ValidationError as e:
        print(f"Validation Error: {e}")

    except Exception as e:
        print(f"Unexpected Error: {e}")