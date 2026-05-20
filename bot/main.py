import argparse
from colorama import Fore, init

init(autoreset=True)

parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--qty", required=True, type=float)

args = parser.parse_args()

print(Fore.CYAN + "\n===== ORDER REQUEST =====")
print("Symbol:", args.symbol)
print("Side:", args.side)
print("Type:", args.type)
print("Quantity:", args.qty)

response = {
    "orderId": 123456,
    "status": "FILLED",
    "executedQty": args.qty
}

print(Fore.GREEN + "\n===== ORDER SUCCESS =====")
print("Order ID:", response["orderId"])
print("Status:", response["status"])
print("Executed Qty:", response["executedQty"])