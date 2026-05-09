import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode


class BinanceFuturesClient:
    def __init__(self, api_key, api_secret, base_url, logger):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url.rstrip("/")
        self.logger = logger

    def _sign_params(self, params):
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def post_signed(self, endpoint, params):
        params["timestamp"] = int(time.time() * 1000)
        params["recvWindow"] = 5000
        signed_params = self._sign_params(params)

        url = f"{self.base_url}{endpoint}"
        headers = {"X-MBX-APIKEY": self.api_key}

        self.logger.info(f"REQUEST POST {url} | params={params}")

        try:
            response = requests.post(
                url,
                headers=headers,
                params=signed_params,
                timeout=10
            )

            self.logger.info(
                f"RESPONSE status={response.status_code} | body={response.text}"
            )

            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError:
            self.logger.error(f"API ERROR: {response.text}")
            raise Exception(f"Binance API Error: {response.text}")

        except requests.exceptions.RequestException as e:
            self.logger.error(f"NETWORK ERROR: {str(e)}")
            raise Exception(f"Network Error: {str(e)}")
