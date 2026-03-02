"""
File: router.py
Author: Ali Reza (Aro) Omrani
Email: omrani.alireza95@gmail.com

Description
---------
This module defines the routing logic for the application. It maps different categories of requests to their corresponding handler functions.
Each handler function is responsible for processing requests related to its category and returning appropriate responses.
"""

from handlers import handle_general, handle_order

CATEGORIES_TO_HANDLERS = {
    "general": handle_general,
    "order": handle_order,
}
