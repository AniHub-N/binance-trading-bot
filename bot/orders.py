from bot.client import BinanceClient
from bot.logging_config import logger


class OrderManager:
    def __init__(self):
        self.client = BinanceClient()

    def _place_order(self, params):
        endpoint = "/fapi/v1/order"

        logger.info("POST %s", endpoint)
        logger.info("Request: %s", params)

        response = self.client.signed_request(
            "POST",
            endpoint,
            params
        )

        try:
            response.raise_for_status()
        except Exception:
            print(response.json())
            raise

        logger.info("Response: %s", response.json())

        order = response.json()

        return self.get_order(order["symbol"], order["orderId"])

    def place_market_order(self, symbol, side, quantity):
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": "MARKET",
            "quantity": quantity,
            "newOrderRespType": "RESULT"
        }

        return self._place_order(params)

    def place_limit_order(self, symbol, side, quantity, price):
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": "LIMIT",
            "quantity": quantity,
            "price": price,
            "timeInForce": "GTC",
            "newOrderRespType": "RESULT"
        }

        return self._place_order(params)

    def get_order(self, symbol, order_id):
        params = {
            "symbol": symbol.upper(),
            "orderId": order_id
        }

        response = self.client.signed_request(
            "GET",
            "/fapi/v1/order",
            params
        )

        return response.json()
