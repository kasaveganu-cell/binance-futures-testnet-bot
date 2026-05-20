import argparse
from colorama import Fore, init

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type
)

init(autoreset=True)

parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--qty", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

if not validate_side(args.side):
    print(Fore.RED + "Invalid side")
    exit()

if not validate_order_type(args.type):
    print(Fore.RED + "Invalid order type")
    exit()

if args.type.upper() == "LIMIT" and not args.price:
    print(Fore.RED + "LIMIT order requires --price")
    exit()

print(Fore.CYAN + "\n===== ORDER REQUEST =====")
print("Symbol:", args.symbol)
print("Side:", args.side)
print("Type:", args.type)
print("Quantity:", args.qty)

response = place_order(
    symbol=args.symbol,
    side=args.side,
    order_type=args.type,
    quantity=args.qty,
    price=args.price
)

if response:
    print(Fore.GREEN + "\n===== ORDER SUCCESS =====")
    print("Order ID:", response.get("orderId"))
    print("Status:", response.get("status"))
    print("Executed Qty:", response.get("executedQty"))
else:
    print(Fore.RED + "\nOrder Failed")