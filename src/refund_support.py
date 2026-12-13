import re

from src.state import CustomerSupportState
from src.order_tracking import load_orders

def refund_support(state: CustomerSupportState):
    try:
        user_query = state["user_query"]

        order_match = re.search(
            r"\bORD\d+\b",
            user_query,
            re.IGNORECASE
        )

        if not order_match:
            return {
                "refund_information": (
                    "Please provide your order ID so I can "
                    "check your refund or return request."
                )
            }

        order_id = order_match.group().upper()

        # Load order records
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
                "refund_information": (
                    f"Sorry, I could not find order {order_id}. "
                    "Please check your order ID."
                )
            }

        # Retrieve order information
        refund_status = order_details["refund_status"]
        order_status = order_details["status"]
        product_name = order_details["product_name"]

        # Check refund status
        if refund_status == "Eligible for Return":

            refund_information = f"""
            Order ID: {order_id}
            Product: {product_name}
            Order Status: {order_status}
            Refund Status: {refund_status}

            This order is eligible for return.
            You can proceed with a return request.
            """

        elif refund_status == "Refund Requested":

            refund_information = f"""
            Order ID: {order_id}
            Product: {product_name}
            Order Status: {order_status}
            Refund Status: {refund_status}

            Your refund request has already been submitted.
            """

        elif refund_status == "Not Requested":

            refund_information = f"""
            Order ID: {order_id}
            Product: {product_name}
            Order Status: {order_status}
            Refund Status: {refund_status}

            No refund request has been submitted yet.
            Please check the return policy before proceeding.
            """

        else:

            refund_information = f"""
            Order ID: {order_id}
            Product: {product_name}
            Refund Status: {refund_status}
            """

        return {
            "refund_information": refund_information.strip()
        }

    except Exception as error:

        raise RuntimeError(
            f"Refund support failed: {error}"
        ) from error
