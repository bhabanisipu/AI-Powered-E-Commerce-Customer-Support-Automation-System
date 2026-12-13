
from typing import Literal

from src.state import CustomerSupportState


# Conditional routing function
def route_by_intent(
    state: CustomerSupportState
) -> Literal[
    "order_tracking",
    "refund_support",
    "product_enquiry"
]:

    intent = state.get("intent")

    if intent == "order_tracking":

        return "order_tracking"

    elif intent == "refund_support":

        return "refund_support"

    elif intent == "product_enquiry":

        return "product_enquiry"

    else:

        raise ValueError(
            f"Invalid customer intent: {intent}"
        )
