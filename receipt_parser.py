import re

with open("raw.txt", "r", encoding="utf-8") as file:
    data = file.read()

date = re.search(r"Date:\s*(\d{4}-\d{2}-\d{2})", data)
if date:
    print(f"Date: {date.group(1)}")

time = re.search(r"Time:\s*(\d{2}:\d{2})", data)
if time:
    print(f"Time: {time.group(1)}")

products = re.findall(r"(\d+)x\s+(.+?)\s+(\d+) KZT", data)

print("\nProducts:")
for qty, name, price in products:
    print(f"{name} - Quantity: {qty}, Price: {price} KZT")

subtotal = re.search(r"Subtotal:\s*(\d+) KZT", data)
tax = re.search(r"Tax.*:\s*(\d+) KZT", data)
total = re.search(r"Total:\s*(\d+) KZT", data)

if subtotal:
    print(f"\nSubtotal: {subtotal.group(1)} KZT")
if tax:
    print(f"Tax: {tax.group(1)} KZT")
if total:
    print(f"Total: {total.group(1)} KZT")