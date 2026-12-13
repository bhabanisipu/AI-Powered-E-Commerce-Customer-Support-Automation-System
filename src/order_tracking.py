import json
import re

from pathlib import Path

from src.state import CustomerSupportState

BASE_DIR = Path(__file__).resolve().parent.parent

ORDERS_FILE = BASE_DIR / "data" / "orders.json"

def load_orders():

    try:

        if not ORDERS_FILE.exists():
            raise FileNotFoundError(
                f"Orders file not found: {ORDERS_FILE}"
            )

        with open(
            ORDERS_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            orders = json.load(file)

        return orders

    except json.JSONDecodeError as error:

        raise ValueError(
            f"Invalid JSON format in orders.json: {error}"
        ) from error

    except Exception as error:

        raise RuntimeError(
            f"Failed to load orders: {error}"
        ) from error


# Order tracking node
def order_tracking(state: CustomerSupportState):

    try:
        user_query = state["user_query"]
        order_match = re.search(
            r"\bORD\d+\b",
            user_query,
            re.IGNORECASE
        )
        if not order_match:
            return {
                "order_information": (
                    "Please provide your order ID so I can "
                    "check your order status."
                )
            }
        order_id = order_match.group().upper()

        orders = load_orders()

        # Find matching order
        order_details = next(
            (
                order for order in orders
                if order["order_id"] == order_id
            ),
            None
        )

        if order_details is None:

            return {
                "order_information": (
                    f"Sorry, I could not find order {order_id}. "
                    "Please check your order ID."
                )
            }

        # Prepare order information
        order_information = f"""
        Order ID: {order_details['order_id']}
        Product: {order_details['product_name']}
        Order Status: {order_details['status']}
        Order Date: {order_details['order_date']}
        Expected Delivery: {order_details['expected_delivery']}
        Payment Status: {order_details['payment_status']}
        """

        return {
            "order_information": order_information.strip()
        }

    except Exception as error:

        raise RuntimeError(
            f"Order tracking failed: {error}"
        ) from error
