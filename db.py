"""
file: db.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This file contains the code for loading and merging the customer and order data from JSONL files into Python dictionaries for easy access throughout the application.
"""

import json

# ──────────────────────────────────────────────
# Database configuration
# ──────────────────────────────────────────────

with open("data/db/customer.jsonl", "r") as f:
    CUSTOMERS_LIST = {
        customer["customer_id"]: customer
        for customer in [json.loads(line) for line in f]
    }
with open("data/db/orders.jsonl", "r") as f:
    ORDERS_LIST = {
        order["order_id"]: order for order in [json.loads(line) for line in f]
    }
with open("data/db/refunds.jsonl", "r") as f:
    REFUNDS_LIST = {
        refund["order_id"]: refund for refund in [json.loads(line) for line in f]
    }

if __name__ == "__main__":

    print(ORDERS_LIST)
