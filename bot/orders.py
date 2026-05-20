from bot.client import client
from bot.logging_config import logger

def place_order(symbol, side, order_type, quantity, price=None):

    try:

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity
        }

        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        logger.info(f"Sending Order: {params}")

        response = client.futures_create_order(**params)

        logger.info(f"Response: {response}")

        return response

    except Exception as e:
        logger.error(f"Order Error: {str(e)}")
        print("Error:", str(e))
        return None