import os
import time
import hmac
import hashlib
import requests

from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()


class BinanceClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if api_key is None or api_secret is None:
            raise ValueError("API credentials not found in .env")

        self.api_key: str = api_key
        self.api_secret: str = api_secret

    def _sign(self, params: dict):
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        return signature

    def signed_request(self, method: str, endpoint: str, params=None):
        params = params.copy() if params else {}

        params["timestamp"] = int(time.time() * 1000)
        params["signature"] = self._sign(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        url = self.BASE_URL + endpoint

        if method.upper() == "GET":
            return requests.get(url, headers=headers, params=params)

        elif method.upper() == "POST":
            return requests.post(url, headers=headers, params=params)

        else:
            raise ValueError("Unsupported HTTP method")
        
    def get_balance(self):
        response = self.signed_request("GET", "/fapi/v2/balance")
        response.raise_for_status()
        return response.json()
    
    def get_open_orders(self):
        response = self.signed_request(
            "GET",
            "/fapi/v1/openOrders"
        )

        response.raise_for_status()
        return response.json()